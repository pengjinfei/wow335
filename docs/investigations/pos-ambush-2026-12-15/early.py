"""First ambush progress and Garfrost Deep Freeze protection in the local h5g group."""
import gzip
import sys
from pathlib import Path


def early(run):
    targets = set()
    dead = set()
    casts = {}
    bursts = []
    wards = set()
    ready = False
    with gzip.open(run / 'events.tsv.gz', 'rt') as log:
        for line in log:
            ms, kind, src, dst, spell, entry, value, detail = line.split('\t', 7)
            if entry in ('36840', '36892', '36893') and detail.startswith('unit:'):
                targets.add(src)
                if 'alive=false' in detail:
                    dead.add(src)
            if entry == '36841' and detail.startswith('creature_engage:') and 'spawn_id=0 ' in detail:
                ready = True
                break
            if spell in ('48066', '33206') and detail.startswith('aura:'):
                if detail.startswith('aura:on'):
                    wards.add((src, spell))
                else:
                    wards.discard((src, spell))
            if spell == '72930' and kind == 'spell':
                casts[dst] = int(ms)
            if spell == '70384' and kind == 'damage' and dst in casts:
                protection = sorted(s for g, s in wards if g == dst)
                bursts.append((dst, int(ms) - casts[dst], int(value), protection))
    assert len(targets) == 10 and (not ready or len(dead) == 10), run
    with gzip.open(run / 'Playerbots.txt.gz', 'rt', errors='replace') as log:
        skips = [l.split('along=')[1].split()[0] for l in log if 'skip item=' in l
                 and ('along=960 ' in l or 'along=985 ' in l)]
    return len(dead), ready, skips, bursts


if __name__ == '__main__':
    print('run  first_dead  lower_started  skips  bursts(guid,delay_ms,damage,last_sample_wards)')
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob('realm*/terminal.tsv')):
            print(path.parent, *early(path.parent), flush=True)
