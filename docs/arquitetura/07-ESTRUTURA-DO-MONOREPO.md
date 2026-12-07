# Estrutura do monorepo

> **Atualizado em 07/12/2026:** alinhado à convenção oficial de [docs/11-ESTRATEGIA-TECNICA-NICECAR.md](../11-ESTRATEGIA-TECNICA-NICECAR.md) e [ADR-001](../adr/ADR-001-monorepo-e-separacao-superficies.md).

API e worker de negócio são Python (`uv`). As quatro aplicações web usam Next.js/React (`pnpm`/Turborepo) e os dois aplicativos móveis usam React Native/Expo (`pnpm`).

~~~text
apps/
  api/                       # Python (FastAPI): API central e composição
  worker/                    # Python: jobs assíncronos / outbox do monólito
  site-prestador/            # Next.js/React: site comercial B2B
  site-consumidor/           # Next.js/React: descoberta e conta do consumidor
  painel-prestador/          # Next.js/React: gestão operacional do tenant
  console-codematrix/        # Next.js/React: console interno CodeMatrix (acesso restrito)
  app-consumidor/            # React Native (Expo): app móvel do consumidor
  app-prestador/             # React Native (Expo): app móvel do prestador e campo

packages/
  api-contracts/             # OpenAPI exportado pela API e regras de compatibilidade
  design-tokens/             # Tokens visuais cross-platform compartilháveis
  auth-client/               # Tipos e contrato de sessão/audiências (sem autorização local)
  shared-utils/              # Utilitários puros sem regra de negócio duplicada

infra/
  local/                     # Serviços locais (PostgreSQL Docker Compose, sem segredos)
  deploy/                    # IaC após escolha de cloud (ADR-005)
  observability/             # Configurações futuras de telemetria

docs/
  setup/                     # Baseline, acessos, ambiente e checklist pronto para dev
  arquitetura/               # Blueprint, mapa de aplicações, domínios e ambientes
  adr/                       # ADRs formais (decisões aceitas e pendentes)
  produto/                   # Índice de produto e 10 módulos verticais
  comercial/                 # Inventário de bloqueios comerciais, jurídicos e fiscais
  operacao/                  # Guias e runbooks operacionais
  seguranca/                 # Limites do console CodeMatrix e da API
  agents/                    # Papéis e prompts especializados
  antigravity/               # Pacote de execução Antigravity

scripts/                     # Verificação poliglota, checagem de segredos e OpenAPI
~~~

## Dependências permitidas

- Cada app depende de pacotes internos públicos; nunca do src privado de outra app.
- Client deriva do contrato OpenAPI; backend ainda valida toda entrada.
- API importa módulos; UI não importa api/src/modules.
- UI web/native são separadas; compartilham tokens e padrões, não componentes incompatíveis.
- Configs compartilhadas pequenas; evitar pacote genericamente chamado shared.
- pnpm é candidato para workspace JavaScript/TypeScript; uv é candidato para Python. Orquestração poliglota e CI devem ser validados antes do scaffold.
- Node.js pode ser necessário para instalar, testar e construir os frontends Next.js. Isso não cria API/backend em Node.
- Deploy não precisa ser conjunto: apps web, apps móveis, API e worker têm ciclos e configurações próprios.
