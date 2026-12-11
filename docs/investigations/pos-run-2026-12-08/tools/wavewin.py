"""Final-fight summary for a PoS run (read-only): the last fight is the damage stretch after the last >=15 s gap.
usage: python3 wave.py <db> <attempt_id>"""
import subprocess, sys, collections

db, attempt = sys.argv[1], sys.argv[2]
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
ROLE = {0: "tank", 1: "heal", 2: "rogue", 3: "mage", 4: "shaman"}


def q(sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


slot = {int(g): ROLE[int(s)] for s, g in q("SELECT slot, character_guid FROM raidtest_accounts "
                                            "WHERE scenario_key='heroic-pos-run-h5g'")}
rows = [(int(t), int(s), int(d), e, int(v)) for t, s, d, e, v in
        q(f"SELECT rel_ms, source_guid, target_guid, actor_entry, value FROM raidtest_events "
          f"WHERE attempt_id={attempt} AND event_type='damage' ORDER BY rel_ms")]
import os; WIN = [int(x) for x in os.environ["WIN"].split(",")]; start = WIN[0]
for a, b in []:
    if b[0] - a[0] >= 15000:
        start = b[0]
fight = [r for r in rows if WIN[0] <= r[0] <= WIN[1]]
entry, taken, p_taken = {}, collections.Counter(), collections.Counter()
for t, s, d, e, v in fight:
    if s in slot and d not in slot:
        taken[d] += v
    elif d in slot and s not in slot:
        entry[s] = e
        p_taken[slot[d]] += v
ids = {e for e in entry.values() if e != "0"} or {"0"}
names = dict(q("SELECT entry, name FROM acore_world.creature_template WHERE entry IN (%s)" % ",".join(ids)))
deaths = q(f"SELECT rel_ms, source_guid, target_guid, detail FROM raidtest_events WHERE attempt_id={attempt} "
           f"AND event_type='death' ORDER BY rel_ms")
print(f"final fight starts {start / 1000:.0f} s")
for t, s, k, det in deaths:
    t, s, k = int(t), int(s), int(k)
    pos = det.split("unit_pos=")[1].split()[0] if "unit_pos=" in det else "?"
    print(f"  death {slot.get(s, s)} at {(t - start) / 1000:+.1f} s (abs {t / 1000:.0f}) by {names.get(entry.get(k), k)} @ {pos}")
print("  enemies hit:", collections.Counter(names.get(entry.get(g, "?"), "?") for g in taken),
      "dmg each:", sorted(taken.values(), reverse=True))
print("  party damage taken:", dict(p_taken), "total", sum(p_taken.values()))
