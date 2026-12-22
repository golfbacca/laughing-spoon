#!/bin/bash
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
for c in "$@"; do for p in 1 2 3 4 5 6 7; do f=raw/d/${c}_$p.html; [ -s $f ] || { curl -s -m 30 -A "$UA" -o $f "https://kabutan.jp/stock/kabuka?code=$c&ashi=day&page=$p"; sleep 1.2; }; done; done
