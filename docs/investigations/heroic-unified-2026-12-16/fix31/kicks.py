# 打断成绩：kicks.py <批次通配>... [-- <副本,副本>]。可断读条按 控制治疗/大伤害(基础≥5000)/普通 统计断掉和读完；每个打断技能停下/白费的次数。
# 可断与否按服务端条件（PreventionType 沉默 + 标记 0x8），去掉免疫打断的怪（interrupt_immune.txt，查 creature_immunities 得来）
import glob,gzip,re,sys,collections,struct,os
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); C=collections.Counter
K={'1766':'脚踢','2139':'反制','57994':'风剪','8643':'肾击','10308':'制裁'}
b=open(os.path.expanduser('~/IdeaProjects/github/wow335/data/world/dbc/Spell.dbc'),'rb').read(); n,fc,rs,_=struct.unpack('<4I',b[4:20]); S={}
IM=set(open(H+'/interrupt_immune.txt').read().split())
for i in range(n):
    r=struct.unpack_from('<%di'%fc,b,20+i*rs); eff=r[71:74]; aura=r[95:98]
    ctl=any(e==6 and a in(2,5,6,7,8,12,27,60,177) for e,a in zip(eff,aura)) or any(e in(10,67,136) for e in eff)
    dmg=sum(r[80+k]+(r[74+k]+1)/2 for k in range(3) if eff[k]==2)
    S[str(r[0])]=(r[214]==1 and bool(r[33]&8 if r[5]&0x44 else r[31]&8),'控制治疗' if ctl else '大伤害' if dmg>=5000 else '普通')
assert S['72164'][0] and not S['72211'][0]  # 火球可断，射击不可断
def one(r):
    dun=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]; ent={};X=[];I=[];out=C()
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;d=c[7]
        if d.startswith('unit:'): ent[c[2]]=c[5]
        elif 'cast_cancel' in d and len(c[2])!=4:
            X.append((t,c[2])); e=ent.get(c[2],'0')
            if e not in IM and S.get(c[4],(0,))[0]: out['断',S[c[4]][1]]+=1
        elif c[1]=='spell' and len(c[2])==4 and c[4] in K: I.append((t,c[3],K[c[4]]))
        elif c[1]=='spell' and c[5]!='0' and len(c[2])!=4:
            m=re.search(r'cast_ms=(\d+)',d)
            if m and int(m[1])>=500 and c[5] not in IM and S.get(c[4],(0,))[0]: out['完',S[c[4]][1]]+=1
    for t,g,k in I: out['停下' if any(q==g and abs(a-t)<.25 for a,q in X) else '白费',k]+=1
    out['场']=1; return dun,out
if __name__=='__main__':
    a=sys.argv[1:]; only=a[a.index('--')+1].split(',') if '--' in a else None; a=a[:a.index('--')] if '--' in a else a
    with Pool(8) as p: Z=p.map(one,[r for g in a for r in sorted(glob.glob(g+'/realm*')) if os.path.exists(r+'/events.tsv.gz')])
    def show(nm,q):
        z=sum(q,C()); N=z['场']; f=lambda x,y,k:f"{k} {z[x,k]}/{z[x,k]+z[y,k]}"
        print(f'{nm} {N} 场 |',' '.join(f('断','完',k) for k in('控制治疗','大伤害','普通')),'| 停下/出手',' '.join(f('停下','白费',k) for k in K.values()))
    for d in sorted({d for d,_ in Z}): 
        if not only or d in only: show(d,[o for q,o in Z if q==d])
    show('合计',[o for q,o in Z if not only or q in only])
