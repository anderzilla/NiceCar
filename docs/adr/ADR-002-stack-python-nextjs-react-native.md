# ADR-002: Stack poliglota — Python (FastAPI) no backend/worker, Next.js na web e React Native (Expo) no mobile

- **Status:** Aceita para scaffold e fundação (ORM e hospedagem web detalhados em ADR-003 e ADR-005)
- **Data:** 07/12/2026
- **Referências:** `docs/arquitetura/08-DECISOES-ARQUITETURAIS.md` (`ADR-NC-004`, `ADR-NC-006`)

## Contexto
O scaffold inicial (PR #1) possuía scripts apontando para `prisma` e `backend` Node, mas as decisões arquiteturais consolidadas (`ADR-NC-004` e `docs/arquitetura/02-BACKEND-CLEAN-ARCHITECTURE.md`) definiram Python como linguagem do backend central e jobs, Next.js/React para web e React Native para mobile.

## Alternativas consideradas
1. **Python (FastAPI + Pydantic v2) para `apps/api` e `apps/worker`; Next.js (App Router + TypeScript) para web; React Native (Expo + TypeScript) para mobile (escolhida):** alinha-se ao ADR-NC-004, gera OpenAPI nativamente para `packages/api-contracts`, evita backend duplicado em Node e usa `uv` + `pnpm`/Turborepo para builds determinísticos.
2. **Django + DRF no backend:** alternativa madura em Python, porém com acoplamento mais forte ao ORM e menor alinhamento natural com tipagem Pydantic/OpenAPI 3.1 adotada no blueprint.
3. **NestJS/Node no backend:** descartada por decisão explícita do proprietário e `ADR-NC-004`.

## Decisão
- **Backend (`apps/api`) e jobs (`apps/worker`):** Python 3.12+, gerenciado por `uv` (`pyproject.toml` + `uv.lock`), FastAPI + Pydantic v2, `ruff` (lint/format), `mypy` (tipagem) e `pytest` (testes).
- **Web (`site-prestador`, `site-consumidor`, `painel-prestador`, `console-codematrix`):** Next.js 15 + React 19 + TypeScript, gerenciados por `pnpm` (via Corepack) e Turborepo.
- **Mobile (`app-consumidor`, `app-prestador`):** React Native + Expo + TypeScript.
- **Fronteira Node.js:** Node.js é usado exclusivamente para tooling, build e eventual camada de apresentação web (Next.js). **Nenhuma API de negócio concorrente deve ser criada em Node.js.**

## Consequências e riscos
- **Positivas:** uma única autoridade de negócio em Python; contrato OpenAPI exportável e verificável em CI (`scripts/export-openapi.py --check`).
- **Riscos:** monorepo poliglota exige disciplina de toolchain (`uv` + `pnpm`).
- **Mitigação:** versões fixadas (`.python-version`, `.nvmrc`, `packageManager` no `package.json`), lockfiles versionados (`uv.lock` e `pnpm-lock.yaml`) e scripts unificados (`scripts/verify.ps1` e `scripts/verify.sh`).
