#!/usr/bin/env bash
# Genere un certificat auto-signe. Usage : ./generate-certs.sh [nom_ou_ip]
set -e
CN="${1:-localhost}"
mkdir -p nginx/certs
MSYS_NO_PATHCONV=1 openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout nginx/certs/selfsigned.key \
  -out nginx/certs/selfsigned.crt \
  -subj "/CN=${CN}"
echo "Certificat genere pour CN=${CN}"
