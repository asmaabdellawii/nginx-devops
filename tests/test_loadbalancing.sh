#!/usr/bin/env bash
# Usage : ./tests/test_loadbalancing.sh [URL]   (par defaut https://localhost)
URL="${1:-https://localhost}"

echo "== Repartition (30 requetes) =="
for i in $(seq 1 30); do curl -sk "$URL/whoami"; echo; sleep 0.25; done \
  | grep -o 'api[0-9]' | sort | uniq -c

echo "== Redirection HTTP -> HTTPS =="
curl -sI "${URL/https/http}/whoami" | head -n 1

echo "== En-tetes de securite =="
curl -skI "$URL/whoami" | grep -iE "x-frame|x-content|referrer|strict"

echo "== Rate limiting (60 requetes rapides) =="
seq 1 60 | xargs -P 20 -I{} curl -sk -o /dev/null -w "%{http_code}\n" "$URL/whoami" \
  | sort | uniq -c
