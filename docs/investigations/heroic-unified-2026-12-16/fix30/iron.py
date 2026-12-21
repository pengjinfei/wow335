from pathlib import Path
import gzip,json,re,sys,collections
d=Path(sys.argv[1])
groups=collections.Counter()
for p in sorted(d.glob("*/realm*/terminal.json")):
 if '-uk-' not in json.loads(p.read_text())['scenario']: continue
 f=p.parent/'Playerbots.txt.gz'
 if not f.exists():continue
 log=gzip.open(f).read()
 lines=re.findall(rb'dungeon-run bot=\S+ pull item=\d+ along=1084 target=(.*?) attempt=\d+ progress=(\d+)',log)
 groups['uk']+=1
 if lines:
  groups['pulled']+=1
  groups['repeat']+=len(lines)>1
  groups['iron']+=b'Ironhelm' in lines[0][0]
  snap=log[log.index(b'along=1084 target='):].split(b'dungeon-run bot=',1)[0]
  print(p.parent.parent.name,p.parent.name,len(lines),lines[0][0].decode().replace(' ','_'),lines[0][1].decode(),snap.count(b'Ironhelm, spellid: 62124,'),snap.count(b'A:reach pull - OK'),json.loads(p.read_text())['run'])
print(groups)
