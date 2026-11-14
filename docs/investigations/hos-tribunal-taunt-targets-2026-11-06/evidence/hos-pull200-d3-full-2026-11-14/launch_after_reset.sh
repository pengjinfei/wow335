#!/bin/zsh
# Wait past the 12:00 daily instance reset, then preflight and run (preflight re-checks the reset budget).
cd "${0:A:h}"
until [[ $(date +%H%M) -ge 1202 ]]; do sleep 30; done
python3 -u run.py --run > run.log 2>&1
