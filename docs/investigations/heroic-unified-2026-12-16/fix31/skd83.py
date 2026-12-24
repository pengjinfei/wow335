# 斯卡迪战：落地时刻、首目标、落地后全队进战斗用时、鱼叉发射次数、战斗总时长、是否重置
import glob,gzip,re,sys
from concurrent.futures import ProcessPoolExecutor
def j(r):
    if 'heroic-up' not in open(r+'request.json').read(): return
    land=dead=start=None;ev=0;hp=[];ic=[];first='';ct=0
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if 'creature_e' in c[7] and c[5]=='26693':
            if 'engage' in c[7]: land=land or t;first=first or re.search(r'victim=(.*?) victim_entry=(\d+)',c[7])[2]
            else: ev+=1
        elif c[7].startswith('team_stage') and land and not ct and t>=land and l.rstrip().endswith('in_combat=5'): ct=round(t-land,1)
        elif c[7].startswith('unit:') and c[5]=='26693':
            m=re.search(r'pos=(\S+) .*alive=(\w+)',c[7])
            if m[2]=='false' and not dead: dead=t
            elif not start and m[1].startswith('343')==False: start=t
        elif c[1]=='spell' and c[4]=='48641': hp.append(t)
    return '/'.join(r.rstrip('/').split('/')[-2:]),'首目标',first,'全队进战斗秒',ct,'鱼叉',len(hp),'起飞到落地',round((land or 0)-(start or 0)),'落地到死',round((dead or 0)-(land or 0)),'重置',ev
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(5) as p: [print(*x) for x in p.map(j,rs) if x]
