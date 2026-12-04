import sys,gzip,collections
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
for label,files in (('before',[f for f in sys.argv[1:] if 'tauntgate' not in f]),('V1',[f for f in sys.argv[1:] if 'tauntgate' in f])):
    lag=[]; tgt=collections.Counter(); pre=collections.Counter()
    for f in files:
        rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
        prot={r[2] for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')}
        ws=sorted({int(r[0]) for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')})
        for r in rows:
            if r[1]=='spell' and r[2]=='1141' and r[4]=='31789' and r[7].startswith('cast'):
                t=int(r[0]); w=max([x for x in ws if x<=t],default=None)
                if w is None or t-w>6000: continue
                lag.append(t-w); tgt[R.get(r[3],r[3])]+=1
                # who damaged protectors between wave and RD
                for q in rows:
                    if q[1]=='damage' and q[3] in prot and q[2] in R and w<=int(q[0])<=t: pre[R[q[2]]]+=1
    s=sorted(lag); print(label,'RD in wave open',len(s),'ms after spawn median',s[len(s)//2] if s else None,'targets',dict(tgt),'member hits on protectors before RD',dict(pre))
