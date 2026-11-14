#!/bin/zsh
# GD then DTK regression on the same binary; DTK starts only after GD closed cleanly.
E="${0:A:h:h}"
cd "$E/regress-gd-nochase-2026-11-15" && python3 -u run.py --run > run.log 2>&1 && grep -q "ALL FIVE CLOSED" run.log || exit 1
cd "$E/regress-dtk-nochase-2026-11-15" && python3 -u run.py --run > run.log 2>&1
