import struct
def load(p='/Users/nowcoder/IdeaProjects/github/wow335/data/world/dbc/Spell.dbc'):
    b=open(p,'rb').read();n,fc,rs,ss=struct.unpack('<4I',b[4:20]);S=20+n*rs;o={}
    st=lambda k:b[S+k:b.index(b'\0',S+k)].decode('utf8','replace')
    for i in range(n):
        r=struct.unpack_from('<%dI'%fc,b,20+i*rs)
        nm=next((st(r[k]) for k in range(136,152) if r[k] and st(r[k])),'')
        o[r[0]]=dict(name=nm,int=bool(r[31]&8),chint=bool(r[33]&8),prev=r[214],chan=bool(r[5]&0x44),eff=r[71:74],aura=r[95:98],school=r[225],mech=r[3],emech=r[83:86],attr0=r[4],tgt=r[86:92])
    return o
