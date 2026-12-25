#!/bin/bash
# adopt.sh <round> <batch> <plan>: adopt.py on this Mac with go.sh's environment
cd "$(dirname "$0")/.."
eval "$(sed -n 's/^l) \(export .*\) ;;$/\1/p' fix31/go.sh)"
export WOW335_DATA=~/IdeaProjects/github/wow335-data
export HEROIC_BINARY_SHA=$(shasum -a 256 ~/IdeaProjects/github/wow335/azerothcore-wotlk/var/bin/ws-m$1-1223 | cut -d' ' -f1)
exec python3 -u fix31/adopt.py run_m$1.py --plan "$3" --batch "$2"
