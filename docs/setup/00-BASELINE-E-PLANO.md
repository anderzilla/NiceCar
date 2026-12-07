# 00 — Baseline Técnico e Plano de Preparação (Nice Car)

**Data da auditoria:** 07/12/2026  
**Repositório oficial:** `https://github.com/anderzilla/NiceCar`  
**Branch base:** `main` (`4267605` — Merge PR #2 `docs/estrategia-plataforma-nicecar`)  
**Branch de preparação:** `chore/preparacao-plataforma-nicecar`  
**Escopo desta execução:** preparação estrutural, documentação técnica, ambiente local reproduzível, scaffolds mínimos verificáveis e CI. **Nenhuma funcionalidade de negócio implementada nesta etapa.**

---

## 1. Evidências da auditoria

### 1.1 Estado do Git, workspace local e preservação
- **Diretório raiz do workspace local:** `G:\NiceCar` (contém `codigo/`, `documentacao/`, `ia/`, `AGENTS.md`, `CLAUDE.md`, `LEIA-ME.md`, `.mcp.json`, `opencode.json`).
- **Estado pré-clonagem:** nem `G:\NiceCar` nem `G:\NiceCar\codigo` continham diretório `.git`. A pasta `G:\NiceCar\codigo` possuía apenas os 16 arquivos estáticos do scaffold inicial do PR #1 (`.editorconfig`, `.gitattributes`, `.gitignore`, `package.json`, `pnpm-workspace.yaml`, `README.md`, `turbo.json`, `scripts/verify.sh` e 8 arquivos `.gitkeep`).
- **Ação de preservação:** `G:\NiceCar\codigo` foi renomeada para `G:\NiceCar\codigo_backup_pre_clone` (preservada integralmente fora do Git) e `https://github.com/anderzilla/NiceCar.git` foi clonado em `G:\NiceCar\codigo`.
- **Branches remotas observadas:** `main` (padrão), `chore/estrutura-inicial` (PR #1 mergeado em 28/10/2026) e `docs/estrategia-plataforma-nicecar` (PR #2 mergeado em 07/12/2026).
- **Worktrees:** apenas o checkout principal em `G:\NiceCar\codigo`.
- **Protótipo / demonstração:** nenhum código executável de demonstração foi encontrado em `G:\NiceCar` nem nas branches de `anderzilla/NiceCar`. Existe apenas o arquivo estático de apresentação `G:\NiceCar\documentacao\05-apresentacoes\nicecar-fluxos.html` (fora do Git). Caso exista outro checkout local em outra máquina/diretório, ele deve ser reconciliado antes de reaproveitar qualquer código (DEC-02).
- **Credenciais e segredos:** nenhum arquivo `.env` real, chave privada ou token foi encontrado no repositório ou lido/impresso nesta auditoria. Autenticação GitHub verificada via `gh auth status` (conta `anderzilla`, protocolo HTTPS, escopos `gist`, `read:org`, `repo`, `workflow`).

### 1.2 Ambiente local auditado
| Ferramenta | Status | Versão / Observação |
|---|---|---|
| Sistema Operacional | Disponível | Windows NT 10.0.26300.0 |
| Git | Disponível | `2.55.0.windows.3` |
| GitHub CLI (`gh`) | Disponível | `2.102.0` (autenticado como `anderzilla`) |
| Node.js | Disponível | `v24.19.0` |
| npm | Disponível | `11.17.0` |
| Corepack / pnpm | Disponível via Corepack | Corepack `0.35.0`; `corepack pnpm` funcional sem elevação |
| Python | Disponível | `3.12.10` |
| `uv` | Disponível | `0.12.17` |
| Docker CLI | Instalado (daemon parado) | `29.8.2` (`dockerDesktopLinuxEngine` inativo no momento da auditoria) |
| Java / Android SDK / Flutter | Não instalado | Necessário apenas quando houver build nativo Android/iOS nos apps React Native |

### 1.3 Divergências documentais e estruturais encontradas
1. **Nomenclatura de aplicações:**
   - Scaffold do PR #1: `apps/backend`, `apps/web`, `apps/app-oficina`, `packages/shared`, `packages/ui`.
   - Blueprint (`docs/arquitetura/07-ESTRUTURA-DO-MONOREPO.md` e `README.md`): `apps/api`, `apps/worker`, `apps/web-marketing`, `apps/web-consumer`, `apps/web-provider`, `apps/web-admin`, `apps/mobile-consumer`, `apps/mobile-provider`.
   - Estratégia mais recente (`docs/11-ESTRATEGIA-TECNICA-NICECAR.md`, 07/12/2026): `apps/api`, `apps/worker`, `apps/site-prestador`, `apps/site-consumidor`, `apps/painel-prestador`, `apps/console-codematrix`, `apps/app-consumidor`, `apps/app-prestador`, `packages/api-contracts`, `packages/design-tokens`, `packages/auth-client`, `packages/shared-utils`.
   - **Resolução adotada:** alinhar toda a estrutura e documentação à convenção de `docs/11-ESTRATEGIA-TECNICA-NICECAR.md`, atualizando `README.md` e `docs/arquitetura/07-ESTRUTURA-DO-MONOREPO.md`.
2. **Resquícios de stack anterior (NestJS/Prisma):**
   - `package.json` raiz ainda possuía scripts `db:migrate`, `db:seed` e `demo:reset` apontando para `--filter backend exec prisma ...`, enquanto a direção confirmada em `docs/arquitetura/08-DECISOES-ARQUITETURAIS.md` (ADR-NC-004) e `docs/11-ESTRATEGIA-TECNICA-NICECAR.md` define **Python** como backend central e worker, **Next.js/React** na web e **React Native** no mobile.
3. **Ausência de manifests, lockfiles e CI:**
   - Nenhum app ou package continha `package.json` ou `pyproject.toml`.
   - Não existiam `pnpm-lock.yaml`, `uv.lock`, `.env.example`, `infra/local/docker-compose.yml` nem `.github/workflows/`.
   - `scripts/verify.sh` assumia apenas workspaces Node/Turbo sem validação Python, contratos OpenAPI ou checagem de segredos.

---

## 2. Estado atual por aplicação e por domínio

### 2.1 Por aplicação
| Aplicação alvo | Estado antes da preparação | Estado ao final desta preparação |
|---|---|---|
| `apps/api` | Não existia (`apps/backend` tinha apenas `.gitkeep`) | Scaffold Python/FastAPI mínimo com `/health`, grupos de rota (`public`, `consumer`, `provider`, `internal`), OpenAPI exportável e pytest |
| `apps/worker` | Não existia | Scaffold Python mínimo de worker/outbox com teste de smoke |
| `apps/site-prestador` | Não existia (`apps/web` tinha apenas `.gitkeep`) | Scaffold Next.js/React (site comercial B2B) com página inicial de scaffold, lint, typecheck e build verificados |
| `apps/site-consumidor` | Não existia | Scaffold Next.js/React (site do consumidor final) com lint, typecheck e build verificados |
| `apps/painel-prestador` | Não existia | Scaffold Next.js/React (painel web do prestador) com lint, typecheck e build verificados |
| `apps/console-codematrix` | Não existia | Scaffold Next.js/React (console interno CodeMatrix isolado) com lint, typecheck e build verificados |
| `apps/app-consumidor` | Não existia | Scaffold React Native / Expo TypeScript (app do consumidor) com lint e typecheck verificados |
| `apps/app-prestador` | Não existia (`apps/app-oficina` tinha apenas `.gitkeep`) | Scaffold React Native / Expo TypeScript (app do prestador) com lint e typecheck verificados |

### 2.2 Por domínio funcional
Todos os domínios de negócio permanecem **não implementados** (intencionalmente, conforme escopo desta preparação):
- Identidade global, sessões e MFA — *não implementado (apenas contrato arquitetural)*
- Plataforma SaaS (tenants, unidades, planos, entitlements) — *não implementado*
- Consumidor, garagem e `VehicleAccessGrant` — *não implementado*
- Núcleo operacional B2B (clientes, veículos, OS, estoque, agenda, caixa, relatórios) — *não implementado*
- Dez módulos verticais — *não implementado*
- Marketplace / descoberta — *não implementado*
- Operação emergencial Nice Car — *não implementado (bloqueado por decisões jurídicas/fiscais)*
- Pagamentos, ledger e conciliação — *não implementado (bloqueado por PSP/entidade fiscal)*

---

## 3. Decisões confirmadas, propostas e pendentes

### 3.1 Confirmadas
- **Monorepo único** com aplicações implantáveis separadamente (`docs/11-ESTRATEGIA-TECNICA-NICECAR.md`, ADR-NC-003).
- **Superfícies separadas:** 3 sites públicos/cliente/prestador (`site-prestador`, `site-consumidor`, `painel-prestador`), 1 console interno (`console-codematrix`), 2 apps móveis (`app-consumidor`, `app-prestador`).
- **Backend central e dados compartilhados** sem acesso direto ao banco por nenhum frontend; backend valida autenticação, papel, tenant, unidade, relacionamento, finalidade e entitlement.
- **Stack principal (ADR-NC-004):** Python para `apps/api` e `apps/worker`; Next.js/React (TypeScript) para as 4 aplicações web; React Native (Expo/TypeScript) para os 2 apps móveis. Nenhuma API de negócio em Node.js.
- **Módulos verticais:** 10 capacidades modulares dentro do backend e habilitáveis por entitlement, nunca 10 backends ou 10 sites.
- **Separação financeira estrita:** livros distintos para SaaS CodeMatrix, Emergencial Nice Car, serviços diretos do prestador e eventual marketplace futuro.

### 3.2 Propostas adotadas no scaffold (reversíveis via ADR)
- **FastAPI + Pydantic v2 + Uvicorn** na `apps/api` (ADR-NC-004).
- **PostgreSQL 16** com **SQLAlchemy 2 + Alembic** isolados na camada de infraestrutura quando a persistência for implementada (ADR-NC-005).
- **`uv`** como gerenciador de ambiente virtual e lockfile Python (`uv.lock`), com `ruff`, `mypy` e `pytest`.
- **`corepack pnpm`** (`pnpm@9.12.0`) + **Turborepo** para orquestração de workspaces JS/TS (`apps/*` web/mobile e `packages/*`).
- **Exportação OpenAPI** a partir de `apps/api` validada em `packages/api-contracts` (ADR-NC-006).

### 3.3 Pendentes / bloqueadoras (exigem decisão humana)
1. **Emergência Nice Car (jurídico/fiscal):** definir se Nice Car é fornecedora principal ou intermediadora, entidade faturadora, emissão fiscal, seguro, cancelamento e reembolso antes de qualquer cobrança real.
2. **Hospedagem Next.js (ADR-NC-004):** confirmar se `site-prestador`, `site-consumidor`, `painel-prestador` e `console-codematrix` usarão runtime Node.js (SSR/middleware) ou se algum site institucional usará exportação estática.
3. **Compartilhamento do consumidor (DEC-03 / DEC-11):** confirmar escopo inicial de `VehicleAccessGrant` (recomendado: compartilhamento explícito por atendimento).
4. **Piloto B2B e módulo inicial (DEC-01 / DEC-07):** confirmar o primeiro segmento piloto e se existe demonstração anterior a reconciliar (DEC-02).
5. **Cloud, região, OIDC/MFA, PSP e fiscal (DEC-08, DEC-10, DEC-14, DEC-15):** provedor cloud, provedor de identidade/MFA do console interno, PSP SaaS/emergencial e matriz LGPD.

---

## 4. Mapa do estado atual para a estrutura alvo

| Origem (PR #1 / PR #2) | Destino na estrutura alvo | Ação |
|---|---|---|
| `apps/backend/` (apenas `.gitkeep`) | `apps/api/` + `apps/worker/` | Substituído por scaffolds Python independentes |
| `apps/web/` (apenas `.gitkeep`) | `apps/site-prestador/`, `apps/site-consumidor/`, `apps/painel-prestador/`, `apps/console-codematrix/` | Substituído por 4 apps Next.js independentes |
| `apps/app-oficina/` (apenas `.gitkeep`) | `apps/app-consumidor/`, `apps/app-prestador/` | Substituído por 2 apps React Native (Expo) independentes |
| `packages/shared/` e `packages/ui/` (apenas `.gitkeep`) | `packages/api-contracts/`, `packages/design-tokens/`, `packages/auth-client/`, `packages/shared-utils/` | Substituído por pacotes com fronteiras explícitas |
| `infra/.gitkeep` | `infra/local/`, `infra/deploy/`, `infra/observability/` | Criada configuração local (PostgreSQL Docker Compose + templates sem segredos) |
| `docs/` | `docs/setup/`, `docs/arquitetura/`, `docs/adr/`, `docs/produto/`, `docs/comercial/`, `docs/operacao/`, `docs/seguranca/` | Preservados todos os documentos existentes e adicionados setup, ADRs formais e guias de fronteira |
| `scripts/verify.sh` | `scripts/verify.sh`, `scripts/verify.ps1`, `scripts/check-secrets.py`, `scripts/export-openapi.py` | Evoluído para verificação poliglota (JS/TS + Python + OpenAPI + segredos) |

---

## 5. Plano de mudanças desta preparação

1. **Documentação e ADRs (Fase 1):** criar/atualizar documentos de arquitetura, mapa de superfícies, diagramas Mermaid, estratégia de identidade/tenant/compartilhamento, limites do console CodeMatrix, entitlements, ambientes, inventário de bloqueios e ADRs formais em `docs/adr/`.
2. **Reorganização do monorepo (Fase 2):** remover apenas placeholders `.gitkeep` obsoletos (`apps/backend`, `apps/web`, `apps/app-oficina`, `packages/shared`, `packages/ui`) e criar a árvore alvo com fronteiras estritas.
3. **Ambiente e infraestrutura local (Fase 3):** fixar versões (`.python-version`, `.nvmrc`, `package.json`, `pyproject.toml`), criar `.env.example` por superfície sem segredos, `infra/local/docker-compose.yml` (apenas PostgreSQL 16 — sem Redis/broker injustificados) e guia de acessos em `docs/setup/02-ACESSOS-E-AMBIENTE.md`.
4. **Scaffolds mínimos e CI (Fase 4):** criar scaffolds instaláveis/compiláveis para os 8 apps e 4 pacotes, sem regras de negócio; criar scripts de verificação (`verify.ps1`, `verify.sh`, `check-secrets.py`, `export-openapi.py`) e workflow GitHub Actions `.github/workflows/ci.yml` com jobs independentes por app/pacote e `.github/dependabot.yml`.
5. **Validação real e entrega:** instalar dependências, rodar formatação, lint, typecheck, testes de smoke, exportação OpenAPI, checagem de segredos e builds; registrar saídas reais em `docs/setup/01-PRONTO-PARA-DESENVOLVIMENTO.md`; atualizar `README.md`; abrir PR a partir de `chore/preparacao-plataforma-nicecar` sem merge na `main`.

---

## 6. Riscos de perda ou incompatibilidade

| Risco | Mitigação aplicada |
|---|---|
| Perda de arquivos locais em `G:\NiceCar\codigo` | Pasta anterior preservada integralmente em `G:\NiceCar\codigo_backup_pre_clone` antes da clonagem |
| Reescrita da branch `main` ou histórico Git | Trabalho isolado na branch `chore/preparacao-plataforma-nicecar`; nenhum commit direto em `main` e nenhum `push --force` |
| Conflito entre `pnpm` ausente no PATH e Windows PowerShell | Uso de `corepack pnpm` e fornecimento de `scripts/verify.ps1` (nativo Windows) além de `scripts/verify.sh` (Linux/CI) |
| Daemon Docker parado no ambiente local | `infra/local/docker-compose.yml` validado estruturalmente; testes do scaffold não exigem banco ativo para rodar |
| Acoplamento acidental entre apps ou console interno | Limites de importação documentados e scaffolds independentes com `package.json` / `pyproject.toml` próprios |

---

## 7. Comandos planejados de instalação e validação

- **Instalação JS/TS:** `corepack pnpm install`
- **Instalação Python (workspace `uv`):** `uv sync --all-packages --dev`
- **Verificação completa (Windows):** `pwsh`/`powershell -ExecutionPolicy Bypass -File scripts/verify.ps1`
- **Verificação completa (Linux/macOS/CI):** `bash scripts/verify.sh --full`
- **Validação Python isolada:** `uv run pytest`, `uv run ruff check apps/api apps/worker scripts`, `uv run mypy apps/api apps/worker`
- **Validação JS/TS isolada:** `corepack pnpm turbo run lint typecheck build`
- **Validação de contrato OpenAPI:** `uv run python scripts/export-openapi.py --check`
- **Verificação de segredos/arquivos proibidos:** `uv run python scripts/check-secrets.py`
- **Serviço local de banco (quando Docker Desktop estiver ativo):** `docker compose -f infra/local/docker-compose.yml up -d`

---

## 8. Dependências que exigem conta, permissão administrativa ou decisão humana

| Categoria | Dependência | Responsável esperado |
|---|---|---|
| GitHub / Governança | Branch protection na `main`, regras de PR e times revisores | Proprietário do repositório (`anderzilla`) |
| Cloud e DNS | Conta cloud, projeto/VPC, domínios dos 3 sites, subdomínio privado do console e API | Proprietário / Infraestrutura |
| Identidade e MFA | Provedor OIDC/SSO e política de MFA obrigatório para `console-codematrix` | Segurança / Arquitetura |
| Pagamentos (SaaS e Emergencial) | Contratos e credenciais de PSP (sandbox e produção) após definição jurídica | Comercial / Jurídico / Financeiro |
| Fiscal e Contábil | Entidade faturadora, regime tributário, emissão de NFSe/NFe (transição Reforma Tributária 2026) | Contabilidade / Jurídico |
| Privacidade (LGPD) | Matriz controlador/operador, termos de uso, aviso de privacidade e DPO | Jurídico / Produto |
| Lojas móveis | Contas Apple Developer e Google Play Console para `app-consumidor` e `app-prestador` | Proprietário / Mobile |
| Ambiente local opcional | Iniciar Docker Desktop localmente (para PostgreSQL) e instalar Android Studio/Xcode quando iniciar build nativo | Desenvolvedor local |
