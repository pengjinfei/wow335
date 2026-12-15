"""Tribunal: samples of the tank >20 yd and the rogue >25 yd off the room's hold with a stormcaller (27984) as target,
stormcaller lifetimes, and non-tank Tribunal deaths. Usage: stairs.py hN/realm* ..."""
import gzip, sys, re, math, collections
HX, HY = 915.0, 355.0
tot = collections.Counter(); life = []; deaths = 0; runs = 0
for d in sys.argv[1:]:
    al = None; pos = {}; ent_of = {}; born = {}; ent = {}
    seen = False
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 8: continue
        t = int(r[0])
        if r[7].startswith('route_progress'):
            m = re.search(r'along=(\d+)', r[7]); al = m.group(1) if m else al
        if al != '1861': continue
        seen = True
        if r[1] == 'state' and r[7].startswith('pos:') and r[2] in ('1141', '1143'):
            pos[r[2]] = tuple(map(float, r[7][4:].split(',')[:2]))
        if r[5]: ent_of[r[2]] = r[5]
        if r[1] == 'damage' and r[2] in ('1141', '1143'):
            if r[2] in pos and ent_of.get(r[3]) == '27984':
                lim = 20 if r[2] == '1141' else 25
                if math.dist(pos[r[2]], (HX, HY)) > lim: tot[r[2]] += 1
        if r[5] == '27984':
            born.setdefault(r[2], t); ent[r[2]] = t
        if r[1] == 'death' and r[2] in ('1142', '1143', '1144', '1145'): deaths += 1
    runs += seen
    life += [(ent[k] - born[k]) / 1000 for k in born]
life.sort()
print(f"runs={runs} tank>20yd_on_stormcaller={tot['1141']} rogue>25yd_on_stormcaller={tot['1143']} "
      f"stormcaller_life_med={life[len(life)//2] if life else 0:.0f}s nontank_tribunal_deaths={deaths}")
