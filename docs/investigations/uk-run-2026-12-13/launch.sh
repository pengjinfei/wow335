#!/bin/bash
cd "$(dirname "$0")"
B=$1
nohup python3 -u run.py --plan "1:uk,2:uk,3:uk,4:uk,5:uk,6:uk,7:uk,8:uk" --batch $B --run > $B.log 2>&1 &
