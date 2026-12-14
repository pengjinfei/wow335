"""708/712 platforms: seconds the priest->tank line passes within R yd of an Ancient Nerubian Device (game object,
not in the static LOS probe) while both are on the platform (z > 15) and in combat; tank low (<50%) seconds among them;
tank deaths on the platforms. Usage: device_block.py <realm dirs...>"""
import gzip, math, sys
DEV = [(655.7, -719.0), (692.5, -783.9)]
R = 2.0
def seg_dist(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = 0 if L == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L))
    return math.hypot(ax + t * dx - px, ay + t * dy - py)
tot_b = tot_low = runs_b = 0
for d in sys.argv[1:]:
    pos, hp, blocked, low, deaths = {}, {}, 0, 0, []
    last = -1
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8:
            continue
        t = int(p[0]) // 1000
        if p[2] in ('1091', '1092'):
            if p[7].startswith('pos:'):
                pos[p[2]] = tuple(map(float, p[7][4:].split(',')))
            elif p[7].startswith('resource:'):
                kv = dict(x.split('=', 1) for x in p[7][9:].split() if '=' in x)
                a, b = kv['hp'].split('/')
                hp[p[2]] = (int(a) / int(b), kv.get('in_combat') == 'true')
        if p[1] == 'death' and p[2] == '1091' and '1091' in pos and pos['1091'][2] > 15 and pos['1091'][0] > 630:
            deaths.append(t)
        if t != last and '1091' in pos and '1092' in pos and '1091' in hp:
            last = t
            tk, pr = pos['1091'], pos['1092']
            if tk[2] > 15 and pr[2] > 15 and tk[0] > 630 and hp['1091'][1]:
                if any(seg_dist(dv, tk[:2], pr[:2]) < R for dv in DEV):
                    blocked += 1
                    if hp['1091'][0] < 0.5:
                        low += 1
    tot_b += blocked; tot_low += low; runs_b += blocked > 0
    if blocked or deaths:
        print(f'{d}\tblocked_s={blocked}\ttank_low_blocked_s={low}\ttank_deaths_platform={deaths}')
print(f'TOTAL runs={len(sys.argv)-1} runs_blocked={runs_b} blocked_s={tot_b} low_blocked_s={tot_low}')
