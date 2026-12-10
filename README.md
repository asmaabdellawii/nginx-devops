# Nginx Open Source : reverse proxy et répartition de charge

Projet DevOps : Nginx devant 3 instances d'une API FastAPI (Docker Compose).

## Architecture

```
Client ──► Nginx (80 → 443) ──┬──► api1 (FastAPI :8000)
                              ├──► api2 (FastAPI :8000)
                              └──► api3 (FastAPI :8000)
```

Fonctionnalités : reverse proxy, répartition de charge (round robin, least_conn,
ip_hash, weight), tolérance aux pannes, HTTPS, redirection HTTP→HTTPS,
limitation de débit, en-têtes de sécurité, compression gzip, logs détaillés.

## Lancer le projet

```bash
./generate-certs.sh localhost      # certificat auto-signé (clé non versionnée)
docker compose up -d --build
docker compose ps
docker compose exec nginx nginx -t
```

## Tester

```bash
curl -k https://localhost/whoami           # api1 / api2 / api3 en alternance
./tests/test_loadbalancing.sh              # répartition, 301, en-têtes, 429
docker compose stop api2                   # simuler une panne
docker compose start api2
ab -n 1000 -c 50 -k https://localhost/health   # test de charge
```

Compter les requêtes par instance :

```bash
docker compose logs nginx | grep -o 'upstream=[0-9.:]*' | sort | uniq -c
```

## Tests unitaires

```bash
pip install -r requirements-dev.txt
pytest -q
```

## Structure

| Chemin | Rôle |
|---|---|
| `app/main.py` | API FastAPI (+ `/whoami`, `/health`) |
| `Dockerfile` | Image de l'API |
| `docker-compose.yml` | 3 API + Nginx |
| `nginx/nginx.conf` | Configuration Nginx |
| `generate-certs.sh` | Génération du certificat |
| `tests/` | Tests unitaires et script de test de répartition |
| `.github/workflows/nginx.yml` | Pipeline CI |
