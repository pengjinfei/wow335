#!/usr/bin/env python3
"""验「Twilight Apostle 给同伙加血」—— 每只怪累计吃到的伤害 ÷ 它的最大血量。

用法: ak-mob-overheal.py [<since>] [<until>] [<scenario-like>]

为什么这样量：raidtest 不采怪的血线，怪给怪的治疗也不记（OnHeal 只记有队员参与的）。
但 OnDamage 不按队员过滤，每只怪吃到的全部伤害（含宠物/图腾）都在。
一只怪被打死前吃的伤害 = 最大血量 + 被治疗量 + 最后一击溢出。
所以「伤害 / 最大血量」显著 > 1 的只能是被加过血。对照组用没有治疗者的怪。

只算看起来被打死的怪：累计 ≥ 0.9×最大血量，且本场没有 creature_evade（复位会回满血、虚高比值）。
最大血量：英雄 81 级 basehp2=13033 × HealthModifier（这几种精英都是 5）= 65165。
key 一律带 realm（不同 realm 的 attempt id 会重复）。
"""
import collections
import subprocess
import sys

Q = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
MAXHP = 65165
NAMES = {30179: "Twilight Apostle *", 30111: "Twilight Worshipper", 30319: "Twilight Darkcaster",
         30276: "Web Winder", 30277: "Slasher", 30278: "Spell Flinger", 30279: "Deep Crawler",
         30283: "Plague Walker", 30285: "Eye of Taldaram", 30286: "Frostbringer"}
TWILIGHT = {30179, 30111, 30319}
BOTS = "1091 AND 1095"


def query(db, sql):
    out = subprocess.run([Q, "-uacore", "-pacore", db, "-N", "-B", "-e", sql],
                         capture_output=True, text=True).stdout
    return [l.split("\t") for l in out.splitlines() if l.strip()]


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p * len(xs)))]


def main():
    since = sys.argv[1] if len(sys.argv) > 1 else "2000-01-01"
    until = sys.argv[2] if len(sys.argv) > 2 else "2100-01-01"
    sc = sys.argv[3] if len(sys.argv) > 3 else "heroic-ak-run-h5g%"
    att = (f"SELECT a.id FROM raidtest_attempts a JOIN raidtest_runs r ON r.id=a.run_id "
           f"WHERE r.scenario_key LIKE '{sc}' AND r.started_at>='{since}' AND r.started_at<'{until}' "
           f"AND a.duration_ms>0")
    mobs = {}          # (realm, attempt, guid) -> dict
    for rn in range(1, 9):
        db = "acore_characters" if rn == 1 else f"acore_characters{rn}"
        # 怪的 entry：它自己当 source 时带 actor_entry（打人、施法、engage、evade）
        for a, g, ent in query(db, f"""
            SELECT e.attempt_id, e.source_guid, MAX(e.actor_entry) FROM raidtest_events e
            WHERE e.attempt_id IN ({att}) AND e.actor_entry IN ({','.join(map(str, NAMES))})
              AND e.source_guid NOT BETWEEN {BOTS} GROUP BY 1,2"""):
            mobs[(rn, int(a), int(g))] = {"entry": int(ent), "dmg": 0, "evade": False,
                                          "t0": None, "t1": None}
        for a, g, s, t0, t1 in query(db, f"""
            SELECT e.attempt_id, e.target_guid, SUM(e.value), MIN(e.rel_ms), MAX(e.rel_ms)
            FROM raidtest_events e WHERE e.attempt_id IN ({att}) AND e.event_type='damage'
              AND e.target_guid NOT BETWEEN {BOTS} AND e.source_guid <> e.target_guid GROUP BY 1,2"""):
            m = mobs.get((rn, int(a), int(g)))
            if m:
                m["dmg"], m["t0"], m["t1"] = int(s), int(t0), int(t1)
        for a, g in query(db, f"""
            SELECT DISTINCT e.attempt_id, e.source_guid FROM raidtest_events e
            WHERE e.attempt_id IN ({att}) AND e.event_type='state' AND e.detail LIKE 'creature_evade%'"""):
            m = mobs.get((rn, int(a), int(g)))
            if m:
                m["evade"] = True

    # 同一场里，这只怪挨打期间有没有 Apostle 也在挨打（= 同一场战斗里有 Apostle）
    apos = collections.defaultdict(list)
    for (rn, a, g), m in mobs.items():
        if m["entry"] == 30179 and m["t0"] is not None:
            apos[(rn, a)].append((m["t0"], m["t1"]))

    groups = collections.defaultdict(list)
    for (rn, a, g), m in mobs.items():
        if m["evade"] or m["dmg"] < 0.9 * MAXHP:
            continue
        r = m["dmg"] / MAXHP
        groups[NAMES[m["entry"]]].append(r)
        if m["entry"] in TWILIGHT:
            with_ap = any(s <= m["t1"] and e >= m["t0"] for s, e in apos[(rn, a)])
            groups["  暮光怪·同战有 Apostle" if with_ap else "  暮光怪·同战无 Apostle"].append(r)

    print(f"伤害 ÷ 最大血量({MAXHP})，只计 ≥0.9 且未复位的怪   scenario LIKE {sc}\n")
    print(f"{'怪':<26}{'n':>5}{'中位':>8}{'p75':>8}{'p90':>8}{'>1.15占比':>10}")
    for k in sorted(groups, key=lambda k: (k.startswith(" "), -len(groups[k]))):
        xs = groups[k]
        print(f"{k:<26}{len(xs):>5}{pct(xs,.5):>8.2f}{pct(xs,.75):>8.2f}{pct(xs,.9):>8.2f}"
              f"{100*sum(x>1.15 for x in xs)/len(xs):>9.0f}%")


if __name__ == "__main__":
    main()
