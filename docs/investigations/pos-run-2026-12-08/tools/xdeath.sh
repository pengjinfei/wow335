#!/bin/zsh
setopt sh_word_split
M=/opt/homebrew/bin/mysql; C=--defaults-file=/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/$1/batch
for r in $(ls -d realm* | sed 's/realm//'); do
  db=acore_characters; [ $r != 1 ] && db=acore_characters$r
  gzcat realm$r/events.tsv.gz | awk -F'\t' '$2=="death" {print int($1/1000), $3, $4}' | while read t v k; do
    name=$($M $C -N $db -e "select concat(name,'/',class) from characters where guid=$v")
    ent=$(gzcat realm$r/events.tsv.gz | awk -F'\t' -v g=$k '$3==g && $6>0 {print $6; exit}')
    kn=$($M $C -N acore_world -e "select name from creature_template where entry=0$ent")
    last=$(gzcat realm$r/events.tsv.gz | awk -F'\t' -v g=$v -v t=$t '$2=="damage" && $4==g && $1<=t*1000+500 && $1>=t*1000-6000 && $7>0 {s[$5" "$6]+=$7} END{for(k in s) printf "%s:%d ", k, s[k]}')
    echo "realm$r t=$t victim=$name killer=$k/$ent/$kn last6s=[$last]"
  done
done
