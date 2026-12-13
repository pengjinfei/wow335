#!/bin/bash
# usage: probe.sh <realm> "<console command>"...   prints matching new log lines
N=$1; shift
LOG=/tmp/wow335-worldserver-realm$N.log
before=$(wc -l < $LOG)
for c in "$@"; do python3 -c "import os,sys; fd=os.open('/tmp/ac_world_fifo$N', os.O_WRONLY|os.O_NONBLOCK); os.write(fd,(sys.argv[1]+'\n').encode()); os.close(fd)" "$c"; sleep 0.3; done
sleep 1.5
tail -n +$((before+1)) $LOG | grep -E "^(los|path)|los map|path " | cut -c1-400
