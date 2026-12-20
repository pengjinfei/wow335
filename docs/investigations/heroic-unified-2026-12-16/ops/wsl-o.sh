# Round 32 on WSL: sync playerbots 00d4995b -> heroic-r14 and the management repo, build ws-m39-1220, chain wt1-wt2 (ToC, Gundrak, Azjol-Nerub, Forge of Souls; 6 lanes each).
# One stage per call, each checked before the next:
#   ssh windows "wsl -d Ubuntu-24.04 -- bash -l -s <sync|count|build|bin|preflight|go>" < ops/wsl-o.sh
# Needs pb-o.bundle, mgmt-o.bundle, wsl-o.plans in C:\Users\pengjinfei and the keepalive loop running (memory windows-wsl-env).
W=$(wslpath 'C:\Users\pengjinfei')
R=~/IdeaProjects/github/wow335
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
E=$R/docs/investigations/heroic-unified-2026-12-16
PB=$R/azerothcore-wotlk/modules/mod-playerbots
idle() {
  pgrep -fa "chain_remote|run_m[123]|worldserver|ws-m" && { echo "BUSY: a chain or server is still running"; exit 1; }
  [ "$(ss -ltn | grep -cE ':4500[0-5] ')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
}
env_() {
  . ~/.heroic-env; export HEROIC_INTERRUPTED="1:200048+200099,2:200048+200098,3:200097,4:200097,5:200097,6:200097"
  export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m39) WOW335_DATA=~/IdeaProjects/github/wow335-data
}
case "$1" in
sync)
  idle
  [ "$(git -C $PB rev-parse --short=8 HEAD)" = 00d4995b ] || { echo "playerbots HEAD is not 00d4995b: $(git -C $PB log --oneline -1)"; exit 1; }
  [ "$(git -C $R rev-parse --short=8 HEAD)" = 6d086579 ] || { echo "management HEAD is not 6d086579: $(git -C $R log --oneline -1)"; exit 1; }
  cd $PB && git fetch -q $W/pb-o.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD || { echo "playerbots fast-forward FAILED"; exit 1; }
  # ffmerge.sh moves untracked files that the incoming commits add (batch mirrors) to ~/heroic-collide-backup-1218, then fast-forwards.
  cd $R && git fetch -q $W/mgmt-o.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh $W/ffmerge.sh $R
  for d in $R $R/azerothcore-wotlk $PB $R/azerothcore-wotlk/modules/mod-raidtest; do echo "$(basename $d): $(git -C $d branch --show-current) $(git -C $d log --oneline -1 | cut -c1-70)"; git -C $d status --short | grep -v '^??'; done
  ;;
count)  # dry run: how many objects the incremental build would compile (a full rebuild is thousands)
  cd $R/azerothcore-wotlk && cmake --build var/build/obj --target worldserver -- -n 2>/dev/null | grep -o 'Building CXX object [^ ]*' | sort -u > ~/build-heroic-m39.dry
  wc -l < ~/build-heroic-m39.dry; head -30 ~/build-heroic-m39.dry
  ;;
build)
  idle
  cd $R/azerothcore-wotlk
  (setsid nohup bash -lc "nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m39.log 2>&1; echo exit=\$? >> ~/build-heroic-m39.log" > /dev/null 2>&1 &)
  for i in $(seq 1 100); do sleep 5; grep -q '^exit=' ~/build-heroic-m39.log && break; done
  grep -c 'Building CXX' ~/build-heroic-m39.log; tail -3 ~/build-heroic-m39.log | cut -c1-150; date +%H:%M
  ;;
bin)
  grep -n "error:" ~/build-heroic-m39.log && { echo "BUILD FAILED"; exit 1; }
  grep -q "^exit=0" ~/build-heroic-m39.log || { echo "BUILD FAILED (exit)"; tail -5 ~/build-heroic-m39.log; exit 1; }
  cd $R/azerothcore-wotlk
  [ -e var/bin/ws-m39-1220 ] && { echo "var/bin/ws-m39-1220 already exists"; exit 1; }
  cp var/build/obj/src/server/apps/worldserver var/bin/ws-m39-1220 && sha256sum var/bin/ws-m39-1220 | cut -d' ' -f1 > ~/.heroic-binary-sha-m39
  echo "BUILT $(cat ~/.heroic-binary-sha-m39) $(date +%H:%M)"; ls -la var/bin/ws-m39-1220
  ;;
preflight)
  idle; env_
  cp $W/wsl-o.plans $E/ops/wsl-o.plans && cd $E && read -r batch plan < ops/wsl-o.plans
  python3 run_m39.py --plan "$plan" --batch "$batch" 2>&1 | tail -15
  ;;
go)
  idle
  rm -f $L/chain.stop
  cat > ~/heroic-o-go.sh <<'GO'
. ~/.heroic-env; export HEROIC_INTERRUPTED="1:200048+200099,2:200048+200098,3:200097,4:200097,5:200097,6:200097"
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m39) WOW335_DATA=~/IdeaProjects/github/wow335-data
echo "START $HEROIC_BINARY_SHA $(date '+%F %H:%M')"
cd ~/IdeaProjects/github/wow335/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m39.py ops/wsl-o.plans
GO
  (setsid nohup bash -l ~/heroic-o-go.sh > $L/chain_wt.log 2>&1 &)
  sleep 15; cat $L/chain_wt.log; pgrep -fa "chain_remote|run_m39" | cut -c1-150; date +%H:%M
  ;;
*) echo "stage?"; exit 1 ;;
esac
