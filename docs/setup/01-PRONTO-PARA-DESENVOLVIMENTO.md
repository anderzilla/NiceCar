# 01 — Pronto para Desenvolvimento (Nice Car)

**Data:** 07/12/2026  
**Repositório:** `https://github.com/anderzilla/NiceCar`  
**Branch de preparação:** `chore/preparacao-plataforma-nicecar` (baseada em `main` @ `4267605`)  
**Estado:** base técnica organizada, configurável e verificada. **Nenhuma funcionalidade de negócio implementada nesta etapa.**

---

## 1. Árvore final do repositório

```text
NiceCar/
  .github/
    dependabot.yml
    workflows/ci.yml
  apps/
    api/                    # Python (FastAPI) — API central (/health + public/consumer/provider/internal)
    worker/                 # Python — worker assíncrono / outbox
    site-prestador/         # Next.js 15.5 / React 19 — site comercial B2B (porta dev 3001)
    site-consumidor/        # Next.js 15.5 / React 19 — site consumidor final (porta dev 3002)
    painel-prestador/       # Next.js 15.5 / React 19 — painel web do prestador (porta dev 3003)
    console-codematrix/     # Next.js 15.5 / React 19 — console interno CodeMatrix isolado (porta dev 3004)
    app-consumidor/         # React Native / Expo 53 — app móvel do consumidor
    app-prestador/          # React Native / Expo 53 — app móvel do prestador/campo
  packages/
    api-contracts/          # openapi.json exportado de apps/api + tipos de superfície
    design-tokens/          # tokens visuais cross-platform
    auth-client/            # tipos de audiência/sessão (sem autorização local)
    shared-utils/           # utilitários puros
  infra/
    local/docker-compose.yml # PostgreSQL 16 local (sem Redis/broker injustificados)
    deploy/README.md
    observability/README.md
  docs/
    setup/                  # 00-BASELINE-E-PLANO.md, 01-PRONTO-PARA-DESENVOLVIMENTO.md, 02-ACESSOS-E-AMBIENTE.md
    arquitetura/            # blueprint + 09-MAPA-APLICACOES-DOMINIOS-E-AMBIENTES.md
    adr/                    # ADR-001 a ADR-005
    produto/                # índice de produto e 10 módulos verticais
    comercial/              # 01-INVENTARIO-BLOQUEIOS.md
    operacao/               # índice operacional
    seguranca/              # 01-LIMITES-CONSOLE-E-API.md
    agents/                 # preservado
    antigravity/            # preservado
  scripts/
    check-secrets.py        # bloqueia segredos e arquivos proibidos
    export-openapi.py       # exporta/valida contrato OpenAPI da API
    verify.ps1              # verificação completa no Windows
    verify.sh               # verificação completa no Linux/macOS/CI
```

---

## 2. Ferramentas e versões verificadas

| Ferramenta / Pacote | Versão verificada | Fixação no projeto |
|---|---|---|
| Sistema Operacional | Windows NT 10.0.26300.0 | — |
| Git / GitHub CLI (`gh`) | `2.55.0.windows.3` / `2.102.0` | — |
| Python | `3.12.10` | `.python-version`, `pyproject.toml` |
| `uv` | `0.12.17` | `uv.lock` |
| FastAPI / Pydantic / Uvicorn | `0.165.2` / `2.14.4` / `0.55.0` | `apps/api/pyproject.toml`, `uv.lock` |
| Ruff / Mypy / Pytest | `0.17.6` / `1.20.2` / `8.4.2` | `pyproject.toml`, `uv.lock` |
| Node.js / Corepack / pnpm | `v24.19.0` / `0.35.0` / `9.12.0` | `.nvmrc`, `package.json`, `pnpm-lock.yaml` |
| Next.js / React | `15.5.29` / `19.0.0` | `apps/*/package.json`, `pnpm-lock.yaml` |
| Expo / React Native | `~53.0.0` / `0.79.2` | `apps/app-*/package.json`, `pnpm-lock.yaml` |
| TypeScript / Prettier / Turbo | `5.9.3` / `3.10.2` / `2.11.14` | `package.json`, `pnpm-lock.yaml` |
| Docker CLI | `29.8.2` (daemon parado durante esta execução) | `infra/local/docker-compose.yml` |

---

## 3. Comandos reproduzíveis

```powershell
# Instalação determinística
corepack pnpm install --frozen-lockfile
uv sync --all-packages --dev

# Verificação completa (Windows)
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1

# Verificação completa (Linux / macOS / CI)
bash scripts/verify.sh

# Subir PostgreSQL 16 local (quando Docker Desktop estiver em execução)
docker compose -f infra/local/docker-compose.yml up -d
```

---

## 4. Evidências das verificações executadas

Todas as verificações abaixo foram executadas no checkout `chore/preparacao-plataforma-nicecar` com saída real registrada:

| Verificação | Comando | Resultado | Observação |
|---|---|---|---|
| Instalação Python | `uv sync --all-packages --dev` | **PASSOU** (exit 0) | 32 pacotes instalados em `.venv`, `uv.lock` gerado |
| Instalação JS/TS | `corepack pnpm install --no-frozen-lockfile` | **PASSOU** (exit 0) | 11 projetos de workspace resolvidos, `pnpm-lock.yaml` atualizado |
| Segredos e arquivos proibidos | `uv run python scripts/check-secrets.py` | **PASSOU** (exit 0) | `CHECK-SECRETS: OK` |
| Contrato OpenAPI | `uv run python scripts/export-openapi.py --check` | **PASSOU** (exit 0) | `packages/api-contracts/openapi.json` sincronizado com `apps/api` |
| Lint/Format Python | `uv run ruff check` + `ruff format --check` | **PASSOU** (exit 0) | `All checks passed!`, 9 arquivos formatados |
| Tipagem Python | `uv run mypy apps/api apps/worker` | **PASSOU** (exit 0) | `Success: no issues found in 7 source files` |
| Testes Python | `uv run pytest` | **PASSOU** (exit 0) | `4 passed` (inclui bloqueio HTTP 403 em `/api/v1/internal/status`) |
| Formatação JS/TS | `corepack pnpm run format:check` | **PASSOU** (exit 0) | `All matched files use Prettier code style!` |
| Build, Lint, Typecheck, Test JS/TS | `corepack pnpm -r run build/lint/typecheck/test` | **PASSOU** (exit 0) | 4 pacotes + 4 apps Next.js (`next build` estático OK) + 2 apps Expo OK |
| PostgreSQL via Docker Compose | `docker compose -f infra/local/docker-compose.yml up -d` | **NÃO EXECUTADO** | Daemon Docker Desktop não estava ativo na máquina local; arquivo validado estaticamente |

---

## 5. Decisões em aberto e bloqueios

Consulte [docs/comercial/01-INVENTARIO-BLOQUEIOS.md](../comercial/01-INVENTARIO-BLOQUEIOS.md) e [ADR-005](../adr/ADR-005-hospedagem-web-e-decisoes-pendentes.md):
- **BLK-01 / BLK-02:** posição contratual e emissão fiscal da operação emergencial Nice Car (fornecedora principal vs intermediadora; transição Reforma Tributária 2026).
- **BLK-03 / BLK-04:** escolha de PSP (SaaS e Emergencial) e tabela comercial de planos/módulos.
- **BLK-05 / BLK-06:** matriz LGPD (controlador/operador/retenção/DPO) e contratos/seguro de parceiros de campo.
- **BLK-08 / BLK-09:** provedor cloud, OIDC/MFA corporativo do `console-codematrix` e decisão de hospedagem Next.js (runtime Node vs exportação estática).
- **BLK-10 (DEC-02):** confirmar se existe código de demonstração anterior em outra máquina para reconciliação.

---

## 6. Próximo prompt recomendado (Fase 1 de implementação)

> **"Fase 1 — Fundação técnica, banco PostgreSQL e segurança multi-tenant (Nice Car):**  
> A partir da branch `main` (após merge da preparação), implemente em `apps/api` a fundação de persistência (SQLAlchemy 2 + Alembic sobre PostgreSQL 16 em `infra/local/docker-compose.yml`), autenticação com segregação real de audiências (`nicecar:consumer`, `nicecar:provider`, `nicecar:internal`), modelos base de `User`, `Tenant`, `Location`, `Membership`, `Entitlement` e trilha de auditoria append-only. Inclua testes de integração negativos provando isolamento cross-tenant e bloqueio de tokens de consumidor/prestador nas rotas `/api/v1/internal/*`, atualize o contrato OpenAPI em `packages/api-contracts` e valide tudo via `scripts/verify.ps1` / `scripts/verify.sh`."
