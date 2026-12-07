#!/usr/bin/env bash
# Verificação poliglota do monorepo Nice Car (Python + JS/TS + OpenAPI + Segredos).
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$(dirname "$SCRIPT_DIR")"

echo "==> 1/5 Verificação de segredos e arquivos proibidos"
uv run python scripts/check-secrets.py

echo "==> 2/5 Contrato OpenAPI (apps/api -> packages/api-contracts)"
uv run python scripts/export-openapi.py --check

echo "==> 3/5 Python (ruff, mypy, pytest)"
uv run ruff check apps/api apps/worker scripts
uv run ruff format --check apps/api apps/worker scripts
uv run mypy apps/api apps/worker
uv run pytest

echo "==> 4/5 Formatação JS/TS (prettier)"
corepack pnpm run format:check

echo "==> 5/5 Workspaces JS/TS (build, lint, typecheck, test)"
corepack pnpm -r run build
corepack pnpm -r run lint
corepack pnpm -r run typecheck
corepack pnpm -r run test

echo "VERIFY: OK"
