"""Tribunal: per ranged/healer, share of 1 s position samples farther than 15/25 yd from the room hold on the wave
spawn's side (projection on hold->spawn > 0), while a wave add acted in the last 5 s. Usage: ranged_side.py hN/realm* ..."""
import gzip, sys, re, math, collections
HX, HY, SX, SY = 915.0, 355.0, 943.1, 401.4
L = math.hypot(SX - HX, SY - HY); DX, DY = (SX - HX) / L, (SY - HY) / L
n = collections.Counter(); far15 = collections.Counter(); far25 = collections.Counter()
for d in sys.argv[1:]:
    al = None; last_add = -10**9
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 8: continue
        if r[7].startswith('route_progress'):
            m = re.search(r'along=(\d+)', r[7]); al = m.group(1) if m else al
        if r[5] in ('27983', '27984', '27985'): last_add = int(r[0])
        if int(r[0]) - last_add > 5000: continue
        if al != '1861' or r[1] != 'state' or not r[7].startswith('pos:') or r[2] not in ('1142', '1144', '1145'): continue
        x, y = map(float, r[7][4:].split(',')[:2])
        if (x - HX) * DX + (y - HY) * DY <= 0: n[r[2]] += 1; continue
        dist = math.hypot(x - HX, y - HY); n[r[2]] += 1
        far15[r[2]] += dist > 15; far25[r[2]] += dist > 25
print(' '.join(f"{k}: >15 {far15[k]/n[k]:.0%} >25 {far25[k]/n[k]:.0%} (n={n[k]})" for k in sorted(n)))
