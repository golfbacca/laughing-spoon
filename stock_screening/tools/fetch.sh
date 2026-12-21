#!/bin/bash
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
for c in "$@"; do
  f=raw/h/$c.html
  [ -s "$f" ] && continue
  code=$(curl -s -m 30 -A "$UA" -o "$f" -w "%{http_code}" "https://kabutan.jp/stock/holder?code=$c")
  echo "$c $code" >> fetch.log
  sleep 1.5
done
