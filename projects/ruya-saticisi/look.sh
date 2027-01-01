#!/bin/bash
# look.sh مخرج أعمدة عرض أزمنة…  (يصيّر على ثلاث عمليات ويجمع اللقطات)
o=$1 n=$2 w=$3; shift 3; rm -f test/*; for i in 0 1 2; do l=(); j=0; for t in "$@"; do ((j++ % 3 == i)) && l+=($t); done; ((${#l[@]})) && node render.js test "${l[@]}" | grep -v ms & done; wait; python3 sheet.py 'test/*.jpg' $o $n $w
