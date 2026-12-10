# IC-CRM — Initial project scaffold

Internal CRM foundation for OpenShift 4.x. **IC-CRM-001 only:** no CRM data models,
Excel ingestion, customer records, or production deployment are included.

## Stack

Python 3.12 · Django 5.2 · PostgreSQL 17 · Bootstrap 5 · HTMX-ready templates ·
Chart.js-ready frontend · Gunicorn · WhiteNoise · openpyxl · Podman · Git.

## Prerequisites

- Python 3.12 (the local commands below use `python3.12`)
- PostgreSQL 17 running locally, with a database and role created for IC-CRM
- Git; Podman for image acceptance checks

## Local setup

```bash
git clone <your-repository-url> ic-crm
cd ic-crm
git switch task/ic-crm-001
python3.12 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` with local-only values. Create the DB/role using your local PostgreSQL
administration workflow; for example (run as a PostgreSQL administrator):

```sql
CREATE ROLE ic_crm LOGIN PASSWORD 'replace-this-local-password';
CREATE DATABASE ic_crm OWNER ic_crm;
```

Load environment variables into your shell (dotenv is intentionally not a runtime
dependency):

```bash
set -a; . ./.env; set +a
python manage.py check
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

Open http://127.0.0.1:8000/. Liveness: `/healthz`; database readiness: `/readyz`.
The development settings use PostgreSQL from `DB_*` variables.

## Automated tests

Tests use isolated in-memory SQLite so they can run without a PostgreSQL service;
this does not replace validating real PostgreSQL connectivity via `/readyz`.

```bash
.venv/bin/python -m pip install -r requirements.txt
DJANGO_SETTINGS_MODULE=config.test .venv/bin/python manage.py test
DJANGO_SETTINGS_MODULE=config.test .venv/bin/python manage.py check
```

## Container build and arbitrary UID check

```bash
podman build -f Containerfile -t ic-crm:ic-crm-001 .
podman run --rm --user 123456:0 --env DJANGO_SECRET_KEY='local-test-secret-please-change' \
  --env DJANGO_ALLOWED_HOSTS='localhost,127.0.0.1' --env DB_HOST='<postgres-host>' \
  --env DB_NAME='ic_crm' --env DB_USER='ic_crm' --env DB_PASSWORD='<local-password>' \
  -p 8080:8080 ic-crm:ic-crm-001
# In another terminal:
curl -i http://127.0.0.1:8080/healthz
curl -i http://127.0.0.1:8080/readyz
```

For a container-only startup smoke test with no DB, `/healthz` should return 200;
`/readyz` correctly returns 503. OpenShift should provide DB credentials and secret
values via Secret-backed environment variables. The image has no root requirement.

## Settings and conventions

- `config.development`: local debug configuration
- `config.production`: hardened production configuration, requires secret and hosts
- `config.test`: isolated SQLite test configuration
- Locale: Macedonian (`mk`), timezone `Europe/Skopje`, business currency `MKD`
- PostgreSQL settings: `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`,
  `DB_CONN_MAX_AGE`
- `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS`,
  `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_HSTS_SECONDS`

## Security / data handling

Never commit `.env`, workbook/customer files, exports, SQL dumps, or backups.
`.gitignore` excludes common spreadsheet and backup formats. Do not commit actual
secrets. No production deploy or cluster changes are part of this task.

## Scope boundary

Apps `crm`, `accounts`, and `reporting` are registered with minimal AppConfig only.
The dashboard is preliminary. HTMX and Chart.js are not yet integrated into features;
no customer/opportunity schema or workbook mapping is defined in this initialization.
