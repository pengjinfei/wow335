# 真实待编译数：目标文件缺失，或早于任一依赖（来自 .o.d）
import os,sys,re
B=os.path.expanduser('~/IdeaProjects/github/wow335/azerothcore-wotlk/var/build/obj');mt={}
def m(p):
    if p not in mt:
        try: mt[p]=os.stat(p).st_mtime
        except OSError: mt[p]=0
    return mt[p]
n=[];tot=0
for r,_,fs in os.walk(B):
    for f in fs:
        if not f.endswith('.o.d'): continue
        tot+=1;o=os.path.join(r,f[:-2]);t=m(o)
        deps=re.split(r'(?<!\\)\s+',open(os.path.join(r,f)).read().replace('\\\n',' ').split(':',1)[1].strip())
        if not t or any(m(d if d[0]=='/' else os.path.join(B,d))>t for d in deps if d): n.append(o)
print('目标文件',tot,'待编译',len(n)); [print('  ',x.split('/src/')[-1]) for x in n[:int(sys.argv[1]) if len(sys.argv)>1 else 0]]
sys.exit(len(n)>200)
