"""Second-ambush (final fight) metrics per realm for a PoS batch dir (read-only).
usage: python3 cwm.py <batch_dir>   (batch_dir holds realmN/terminal.tsv)"""
import subprocess, sys, collections
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
CW, FW, TANK = "36842", "36841", 1116
INTERRUPTS = {"1766", "57994", "2139"}


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


print("realm result dur  fight@s  len  tank_alive  fb_tank(n)  intr  cw_dmg/party_dmg  cw_dead  wipe_pos")
for d in sorted(Path(sys.argv[1]).glob("realm*/terminal.tsv")):
    n = int(d.parent.name[5:])
    db = "acore_characters" if n == 1 else f"acore_characters{n}"
    row = d.read_text().split("\t")
    a, result, dur = row[1], row[2], int(row[3])
    dmg = [(int(t), int(s), int(g), e, sp, int(v)) for t, s, g, e, sp, v in q(db,
           f"SELECT rel_ms, source_guid, target_guid, actor_entry, spell_id, value FROM raidtest_events "
           f"WHERE attempt_id={a} AND event_type='damage' ORDER BY rel_ms")]
    # fights = damage stretches split at >=15 s gaps; take the first one with a Coldwraith in it (second ambush)
    segs, cur = [], [dmg[0]]
    for x, y in zip(dmg, dmg[1:]):
        if y[0] - x[0] >= 15000:
            segs.append(cur); cur = []
        cur.append(y)
    segs.append(cur)
    fight = next((g for g in segs if any(r[3] == CW for r in g)), segs[-1])
    start = fight[0][0]
    ent = {s: e for t, s, g, e, sp, v in fight if e != "0"}
    party = {1116, 1117, 1118, 1119, 1120}
    out_dmg = collections.Counter()
    fb = [0, 0]
    for t, s, g, e, sp, v in fight:
        if s in party and g not in party:
            out_dmg[ent.get(g, "?")] += v
        if g == TANK and sp == "70277":
            fb[0] += v; fb[1] += 1
    deaths = q(db, f"SELECT rel_ms, source_guid, detail FROM raidtest_events WHERE attempt_id={a} "
                   f"AND event_type='death' AND rel_ms BETWEEN {start} AND {fight[-1][0] + 5000} ORDER BY rel_ms")
    tank_death = next((int(t) for t, s, det in deaths if int(s) == TANK), None)
    # creature deaths have no death row: a unit state with alive=false marks them
    cw_guids = [str(g) for g, e in ent.items() if e == CW]
    cw_dead = int(q(db, f"SELECT COUNT(DISTINCT source_guid) FROM raidtest_events WHERE attempt_id={a} AND rel_ms BETWEEN {start} AND {fight[-1][0] + 5000} "
                       f"AND source_guid IN ({','.join(cw_guids)}) AND detail LIKE 'unit:%alive=false%'")[0][0]) if cw_guids else 0
    end = fight[-1][0]
    intr = q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND event_type='spell' "
                 f"AND spell_id IN ({','.join(INTERRUPTS)}) AND rel_ms BETWEEN {start} AND {end}")[0][0]
    wpos = next((det.split("unit_pos=")[1].split()[0] for t, s, det in reversed(deaths)
                 if int(s) in party and "unit_pos=" in det), "-")
    tot = sum(out_dmg.values()) or 1
    ta = f"{(tank_death - start) / 1000:.0f}s" if tank_death else "alive"
    kinds = ",".join(sorted({e for e in ent.values()}))
    print(f"{n:5d} {result:6s} {dur // 1000:4d} {start // 1000:7d} {(end - start) // 1000:4d}  {ta:>10}  "
          f"{fb[0]:7d}({fb[1]:2d})  {intr:>4}  {out_dmg[CW]:7d}/{tot:<7d} {out_dmg[CW] / tot:4.0%}  {cw_dead}  {wpos}  [{kinds}]")
