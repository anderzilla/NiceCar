# Estrutura proposta do monorepo

Este é um alvo documental, não uma declaração de arquivos já existentes. Criar depois do AG-00/01 sem apagar ou substituir o demo. API e worker de negócio são Python. Next.js/React é a camada web; React Native é a camada mobile.

~~~text
apps/
  api/                       # Python: API central e composição
  worker/                    # Python: jobs assíncronos do monólito
  web-marketing/             # Next.js/React
  web-consumer/              # Next.js/React
  web-provider/              # Next.js/React
  web-admin/                 # Next.js/React, acesso restrito
  mobile-consumer/           # React Native
  mobile-provider/           # React Native

packages/
  api-contracts/             # OpenAPI e regras de compatibilidade
  api-client/                # gerado, não editar à mão
  design-tokens/             # tokens cross-platform
  ui-web/                    # UI web sem regra de negócio
  ui-native/                 # UI mobile sem regra de negócio
  test-support/              # fixtures fictícias

infra/
  local/                     # serviços locais, sem segredos
  deploy/                    # IaC após escolha de cloud
  observability/

docs/
  agents/                    # papéis e prompts especializados
  arquitetura/
  antigravity/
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
