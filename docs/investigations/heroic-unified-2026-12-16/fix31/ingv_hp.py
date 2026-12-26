# ingv_hp.py <批次通配...>：英格瓦尔起身（可被攻击）时血量；起身 4 秒内 / 之后的最低血；治疗二阶段最低蓝；二阶段死亡
import gzip,glob,re,sys,os,statistics as st
from multiprocessing import Pool
R=re.compile(r'resource:hp=(\d+)/(\d+) power_type=(\d) power=(\d+)/(\d+)');U=re.compile(r'unit:.* hp=(\d+)/\d+ alive=(\w+)')
def one(r):
    d=u=None;cur={};rise={};a={};b={};mana=100;de=0
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;m=U.match(c[7])
        if m and c[5]=='23954':
            h=int(m[1])
            if h<=1 and not d: d=t
            elif d and not u and h>1: u=t+4
            if u and m[2]=='false': break
        m=R.match(c[7])
        if m:
            p=100*int(m[1])/int(m[2]);k=c[2]
            if not u or t<u: cur[k]=p
            else:
                x=a if t<u+4 else b; x[k]=min(p,x.get(k,101))
                if k=='1052': mana=min(mana,100*int(m[4])/int(m[5]))
        if u and c[1]=='death' and c[2].startswith('105') and len(c[2])==4: de+=1
    return r,cur,a,b,mana,de
if __name__=='__main__':
    rs=[os.path.dirname(q) for x in sys.argv[1:] for q in sorted(glob.glob(x+'/realm*/request.json')) if 'heroic-uk' in open(q).read()]
    with Pool(6) as p: X=p.map(one,rs)
    n=len(X); al=lambda i:[v for x in X for k,v in x[i].items()]; q=lambda i:[v for x in X for k,v in x[i].items() if k!='1051']
    print(n,'场；起身时血(非坦克) 中位%.0f 最低%.0f <95%%的人次/场 %.1f'%(st.median(q(1)),min(q(1)),sum(v<95 for v in q(1))/n))
    print('  4 秒内最低血(非坦克) 中位%.0f 最低%.0f'%(st.median(q(2)),min(q(2))),'| 4 秒后 <40%% 人次/场 %.2f <30%% %.2f 最低%.0f'%(sum(v<40 for v in al(3))/n,sum(v<30 for v in al(3))/n,min(al(3))),'| 治疗最低蓝 中位%.0f 最低%.0f'%(st.median(x[4] for x in X),min(x[4] for x in X)),'| 二阶段死亡',sum(x[5] for x in X))
