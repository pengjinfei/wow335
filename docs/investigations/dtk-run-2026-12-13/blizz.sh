#!/bin/bash
# T13: Novos Blizzard (59854) ticks per member taken in a row (2 s apart, one 6 s cloud = up to 3); "chan" = the member
# carried a channel aura (Evocation 12051, Mind Flay 48156/48155, Arcane Missiles 42846/42843, Penance 53007,
# Hymn of Hope 64901, Divine Hymn 64843) at the tick. full = 3-tick clouds (never stepped out).
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F"\t" -v r=$r "
BEGIN{split(\"12051 48156 48155 42846 42843 53007 64901 64843\",c,\" \"); for(i in c) ch[c[i]]=1}
\$2==\"state\" && \$3>=1071 && \$3<=1075 && (\$5 in ch) && \$8 ~ /^aura:on/ {on[\$3]=\$1; split(\$8,a,\"left=\"); split(a[2],b,\" \"); until[\$3]=\$1+b[1]+1000}
\$2==\"state\" && \$3>=1071 && \$3<=1075 && (\$5 in ch) && \$8 ~ /^aura:off/ {until[\$3]=0}
\$2==\"damage\" && \$4>=1071 && \$4<=1075 && \$5==59854 && \$7>0 {m=\$4; if (\$1-last[m]<=2600) run[m]++; else run[m]=1; last[m]=\$1; if (run[m]==2) two++; if (run[m]==3) {full++; if (\$1<=until[m]) fullch++}}
END{printf \"%s blizz_2tick=%d blizz_3tick=%d blizz_3tick_channel=%d\\n\", r, two, full, fullch}"; done
