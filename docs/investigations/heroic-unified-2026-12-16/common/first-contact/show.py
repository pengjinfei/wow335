import csv,gzip,sys
from pathlib import Path
rows=[r for r in csv.DictReader(gzip.open(Path(__file__).with_name('clusters.tsv.gz'),'rt'),delimiter='\t') if r['on_tank']=='0' or '--tank' in sys.argv]
d,items=sys.argv[1],set(sys.argv[2].split(','))
for r in rows:
    if r['dungeon']==d and r['item'].split()[-1] in items and r['cat'] not in ('script',) and (len(sys.argv)<4 or r['cat'].startswith(sys.argv[3])):
        print(r['group'][:4], r['lane'], r['t'], r['cat'], r['victim'][:6], r['item'], 'n',r['n']+'/'+r['n_nontank'], 'vd',r['vdist'],'near',r['vic_nearest'],'dtc',r['d_tc'],'dvt',r['d_vt'],'tm',r['tank_moved'],'vm',r['vic_moved'],'cm',r['c_moved'],'F',r['fighting'],'since',r['since'],'pl',r['pull'],'cc',r['ccmark'],r['vic_cc'],'st',r['stealthed'],'pv',r['provoker'],'ld',r['leader'],'tk',r['taken10'],'hp',r['minhp'],'D' if r['died']=='1' else '','re',r['react'],r['react_any'])
