#!/bin/sh
cd "$(dirname "$0")"
exec python3 -u run.py --plan 1:oc,2:oc,3:oc,4:oc,5:oc,6:oc,7:oc,8:oc --batch b1 --run
