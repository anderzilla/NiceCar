# Nice Car

Plataforma automotiva da CodeMatrix composta por **três sites públicos/operacionais**, **um console interno CodeMatrix**, **dois aplicativos móveis** e **um backend Python + plataforma de dados compartilhados**.

> **Estado atual:** base técnica preparada, organizável e verificável (scaffolds independentes + documentação + CI). **Nenhuma funcionalidade de negócio foi implementada ainda.** Consulte [docs/setup/00-BASELINE-E-PLANO.md](docs/setup/00-BASELINE-E-PLANO.md) e [docs/setup/01-PRONTO-PARA-DESENVOLVIMENTO.md](docs/setup/01-PRONTO-PARA-DESENVOLVIMENTO.md).

---

## Mapa de aplicações e pacotes

| Pasta | Tipo / Stack | Finalidade |
|---|---|---|
| `apps/api` | Python (FastAPI) | API central compartilhada (`/health`, `/api/v1/{public,consumer,provider,internal}/*`) |
| `apps/worker` | Python | Jobs assíncronos / outbox do monólito modular |
| `apps/site-prestador` | Next.js / React | Site comercial B2B para prestadores (planos, módulos e contato) |
| `apps/site-consumidor` | Next.js / React | Site do consumidor final (descoberta, conta, garagem e solicitações) |
| `apps/painel-prestador` | Next.js / React | Painel web exclusivo do prestador (tenant, unidades e módulos contratados) |
| `apps/console-codematrix` | Next.js / React | Console interno separado da CodeMatrix (plataforma, contratos, suporte auditado e operação emergencial) |
| `apps/app-consumidor` | React Native (Expo) | Aplicativo móvel do consumidor final |
| `apps/app-prestador` | React Native (Expo) | Aplicativo móvel do prestador (estabelecimento e campo autorizado) |
| `packages/api-contracts` | TypeScript + OpenAPI | Contrato OpenAPI exportado de `apps/api` e tipos compartilhados |
| `packages/design-tokens` | TypeScript | Tokens visuais compartilhados entre web e mobile |
| `packages/auth-client` | TypeScript | Tipos de audiência/sessão (sem regras de autorização no frontend) |
| `packages/shared-utils` | TypeScript | Utilitários puros sem regra de negócio |
| `infra/local` | Docker Compose | PostgreSQL 16 local para desenvolvimento |
| `docs/` | Markdown | Estratégia, arquitetura, ADRs, segurança, bloqueios e guias de setup |
| `scripts/` | Python / Shell / PowerShell | Verificação poliglota, checagem de segredos e validação de contrato OpenAPI |

Node.js é usado apenas para tooling, build e camada de apresentação web (Next.js). **A API central e toda lógica de negócio são Python.** Nenhum frontend acessa o banco de dados diretamente.

---

## Comandos verificados

Pré-requisitos: Python `3.12` + `uv`, Node.js `20.18+` (verificado em `24.19.0`) + Corepack (`pnpm@9.12.0`).

```powershell
# Instalação determinística
corepack pnpm install --frozen-lockfile
uv sync --all-packages --dev

# Verificação completa (segredos + OpenAPI + Python + JS/TS + builds)
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1   # Windows
bash scripts/verify.sh                                        # Linux / macOS / CI

# Verificações individuais
uv run python scripts/check-secrets.py
uv run python scripts/export-openapi.py --check
uv run ruff check apps/api apps/worker scripts
uv run mypy apps/api apps/worker
uv run pytest
corepack pnpm -r run build
corepack pnpm -r run lint
corepack pnpm -r run typecheck
corepack pnpm -r run test

# PostgreSQL local (opcional no scaffold; requer Docker Desktop ativo)
docker compose -f infra/local/docker-compose.yml up -d
```

---

## Documentação principal

- [Estratégia técnica e de produto (decisão vigente)](docs/11-ESTRATEGIA-TECNICA-NICECAR.md)
- [Planejamento estratégico de execução](docs/12-PLANO-ESTRATEGICO-EXECUCAO-NICECAR.md)
- [Checklist de live test e independência futura](docs/13-CHECKLIST-PRODUCAO-E-FUTURA-INDEPENDENCIA-NICECAR.md)
- [Identidade visual e fluxos](docs/14-IDENTIDADE-VISUAL-E-FLUXOS-NICECAR.md)
- [Pacote visual e protótipo conceitual](deliverables/NiceCar_Visual_Identity/README.md)
- [Fluxograma editável](docs/FLUXOGRAMA-NICECAR.drawio) · [como editar](docs/COMO-EDITAR-FLUXOGRAMA-NICECAR.md)
- [Baseline técnico e plano de preparação](docs/setup/00-BASELINE-E-PLANO.md)
- [Pronto para desenvolvimento (evidências e próximos passos)](docs/setup/01-PRONTO-PARA-DESENVOLVIMENTO.md)
- [Guia de acessos e ambiente local](docs/setup/02-ACESSOS-E-AMBIENTE.md)
- [Mapa de aplicações, domínios, identidade e ambientes](docs/arquitetura/09-MAPA-APLICACOES-DOMINIOS-E-AMBIENTES.md)
- [Limites do Console CodeMatrix e da API](docs/seguranca/01-LIMITES-CONSOLE-E-API.md)
- [Inventário de bloqueios comerciais, jurídicos e fiscais](docs/comercial/01-INVENTARIO-BLOQUEIOS.md)
- [ADRs formais](docs/adr/README.md)
