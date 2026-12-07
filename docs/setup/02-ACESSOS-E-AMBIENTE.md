# 02 — Guia de Ambiente Local e Acessos de Desenvolvimento

**Data:** 07/12/2026  
**Regra de segurança:** nunca versionar arquivos `.env`, tokens, chaves privadas ou dados pessoais. Use apenas os arquivos `.env.example` como modelo.

---

## 1. Pré-requisitos e versões fixadas

| Ferramenta | Versão alvo / fixada | Arquivo de fixação |
|---|---|---|
| Python | `3.12` (`3.12.x`) | `.python-version`, `pyproject.toml` |
| `uv` | `>= 0.5` (verificado em `0.12.17`) | `uv.lock` |
| Node.js | `24` (ou `>= 20.18` LTS) | `.nvmrc`, `package.json` (`engines`) |
| `pnpm` (via Corepack) | `9.12.0` | `package.json` (`packageManager`), `pnpm-lock.yaml` |
| Git | `>= 2.40` | — |
| Docker Desktop (opcional no scaffold) | Engine compatível com Compose v2 | `infra/local/docker-compose.yml` |

---

## 2. Preparação do ambiente local (reproduzível)

Na raiz do repositório (`codigo/` no workspace `G:\NiceCar`):

```powershell
# 1. Instalar dependências JS/TS (respeitando pnpm@9.12.0 via Corepack)
corepack pnpm install --frozen-lockfile

# 2. Criar virtualenv local (.venv) e instalar dependências Python (api + worker + dev)
uv sync --all-packages --dev

# 3. Copiar variáveis de exemplo (sem segredos reais) quando for executar os serviços
Copy-Item .env.example .env

# 4. (Opcional) Subir PostgreSQL 16 local quando o Docker Desktop estiver em execução
docker compose -f infra/local/docker-compose.yml up -d
```

---

## 3. Acessos de desenvolvimento e validação (sem segredos)

### 3.1 Repositório GitHub (`anderzilla/NiceCar`)
- **Acesso necessário:** leitura/escrita em branches de trabalho (`chore/*`, `feat/*`, `fix/*`, `docs/*`) e abertura de Pull Requests para `main`.
- **Como validar sem expor tokens:**
  ```powershell
  gh auth status
  git remote -v
  ```
- **Convenção de branch e revisão:**
  - Nunca fazer commit direto na `main` nem `git push --force` em branches compartilhadas.
  - Naming: `tipo/descricao-curta` (ex.: `chore/preparacao-plataforma-nicecar`, `feat/api-identidade-base`).
  - Todo PR deve passar pelos checks obrigatórios de CI (Python + Web + Mobile + OpenAPI + Secrets).

### 3.2 Papéis esperados
| Papel | Responsabilidade |
|---|---|
| Desenvolvedor | Cria branch a partir de `main`, roda verificação local, abre PR com evidências |
| Revisor técnico / Arquiteto | Valida fronteiras entre superfícies, isolamento multi-tenant, contratos OpenAPI e ADRs |
| Mantenedor / Release | Aprova merge na `main` após CI verde e coordena deploys em homologação/produção |
| Segurança / Proprietário | Aprova mudanças em permissões do `console-codematrix`, OIDC/MFA, PSP e regras LGPD |

### 3.3 Acessos externos futuros (ainda não provisionados)
Nenhum serviço pago ou credencial externa foi criado nesta preparação. Antes das fases correspondentes, o proprietário ou time de infraestrutura precisará conceder:

| Serviço / Conta | Quando será necessário | Status atual | Responsável |
|---|---|---|---|
| Branch protection na `main` (GitHub) | Imediato (após merge deste PR) | Pendente de configuração | Proprietário (`anderzilla`) |
| Conta Cloud + PostgreSQL gerenciado + Secret Manager | Fase 1 (homologação) | Não provisionado | Proprietário / Infra |
| DNS e certificados TLS (3 sites, console privado, API) | Fase 1 / Fase 4 | Não provisionado | Proprietário / Infra |
| Provedor OIDC / SSO com MFA corporativo | Fase 1 (antes de dados reais no console) | Não escolhido | Arquitetura / Segurança |
| Object Storage (anexos, fotos, documentos) | Fase 2 | Não provisionado | Infraestrutura |
| Provedor de e-mail / SMS / push notifications | Fase 2 / Fase 5 | Não escolhido (usar Mock no dev) | Produto / Infra |
| PSP (assinatura SaaS e operação emergencial) | Fase 4 / Fase 6 (após `BLK-01`–`BLK-04`) | Bloqueado por jurídico/comercial | Comercial / Jurídico / Financeiro |
| Google Play Console e Apple Developer | Fase 5 (publicação dos 2 apps) | Não provisionado | Proprietário / Mobile |
