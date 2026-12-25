# probe.sh <89x|90>：本机开一路古达克，队伍进本后发寻路查询，再停
N=$1; B=lprobe${N%x}b; X=/private/tmp/heroic-ro-gBiLXaL7; D=/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16; R=$D/$B/realm1/runtime.txt
cd /Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216; KIND=probe BIN=m${N%x} bash docs/investigations/heroic-unified-2026-12-16/fix31/go.sh $N l || exit 1
s() { python3 -c "import os,sys;fd=os.open('$X/$B-realm1.fifo',os.O_WRONLY|os.O_NONBLOCK);os.write(fd,(sys.argv[1]+'\n').encode())" "$1"; sleep 0.6; }
for i in $(seq 1 60); do grep -q "along=" $D/$B.log 2>/dev/null && break; grep -q "ALL CLOSED" $D/$B.log 2>/dev/null && break; sleep 5; done
for q in "1749.25 764.56 108.0 1749.42 764.54 107.5" "1749.25 764.56 108.0 1749.42 764.54 106.0" "1749.25 764.56 108.0 1749.42 764.54 105.0" "1749.32 764.58 106.82 1749.47 764.54 104.5" "1749.32 764.58 106.82 1749.47 764.54 103.7" "1748.0 764.0 108.0 1748.1 764.0 106.0"; do s "raidtest path Lrfsmwanfive $q points"; done
sleep 3; tr -d '\033' < $R | grep -aE "path map=|path_point|path:"; s "raidtest stop"; echo "SENT STOP $(date +%T)"
