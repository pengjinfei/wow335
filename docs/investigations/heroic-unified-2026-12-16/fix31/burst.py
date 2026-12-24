import gzip,re,sys,glob
# 每段连续 pack not pulled：条数、坦克到目标距离起止、期间盗贼成功动作
for r in sys.argv[1:]:
    seg=[];last=0;acts=[];rg=None
    def out():
        if len(seg)>=12: print('/'.join(r.split('/')[-2:]),len(seg),'条',seg[0][0],'坦',[s[1] for s in seg][::max(1,len(seg)//8)],'贼',seg[0][2],'->',seg[-1][2],'| tick',ticks,'| 动作',acts[:14])
    ticks=0
    for n,l in enumerate(gzip.open(r+'/Playerbots.txt.gz','rt',errors='replace')):
        if 'pack not pulled' in l:
            m=re.search(r'bot=(\w+).*target=(.*?) refused.*tank ([\d.]+) yd from it, bot ([\d.]+)',l)
            if seg and n-last>900: out();seg=[];acts=[];ticks=0
            rg=m[1];seg.append((m[2],float(m[3]),float(m[4])));last=n
        elif seg and n-last<900 and l.startswith(rg+' '):
            if 'AI Tick' in l: ticks+=1
            x=re.search(r' A:(.*) - OK',l)
            if x: acts.append(x[1])
    out()
