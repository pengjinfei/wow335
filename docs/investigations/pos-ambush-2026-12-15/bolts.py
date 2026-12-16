"""First successful Frostbolt casts in the first 8 s of each ambush wave, by distinct caster."""
import gzip
import sys
from pathlib import Path


def first_bolts(run):
    waves = {}
    start = None
    for line in gzip.open(run / "events.tsv.gz", "rt"):
        ms, kind, src, dst, spell, entry, value, detail = line.split("\t", 7)
        if entry == '36842' and detail.startswith('creature_engage:') and 'spawn_id=0 ' in detail:
            wave = 'lower' if float(detail.split(' pos=')[1].split(',')[1]) > 0 else 'upper'
            start, casters, buffs, bolts = waves.setdefault(wave, (int(ms), set(), [], {}))
            casters.add(src)
        if start is None or kind != 'spell' or int(ms) - start >= 8000:
            continue
        if src == '1132' and spell in ('48170', '10060', '60517') and int(ms) - start < 2000:
            buffs.append(spell)
        if src in casters and spell == '70277' and 'miss=0 ' in detail:
            bolts.setdefault(src, dst)
    for _, casters, _, bolts in waves.values():
        assert len(casters) == 2 and len(bolts) <= 2, run
    return waves


if __name__ == '__main__':
    print('run  wave  priest_buffs  first_bolts')
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob('realm*/events.tsv.gz')):
            for label, (_, _, buffs, bolts) in first_bolts(path.parent).items():
                print(path.parent, label, ','.join(buffs) or '-', ','.join(sorted(bolts.values())) or '-')
