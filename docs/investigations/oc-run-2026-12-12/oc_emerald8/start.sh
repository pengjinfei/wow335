#!/bin/sh
cd "$(dirname "$0")"
exec python3 -u run.py --plan 1:oc,2:oc,3:oc,4:oc,5:dtk,6:dtk,7:dtk,8:dtk --batch b1 --run
