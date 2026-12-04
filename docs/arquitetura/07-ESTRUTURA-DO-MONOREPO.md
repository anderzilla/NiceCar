# Estrutura proposta do monorepo

Este é um alvo de scaffold, não uma declaração de arquivos já existentes. Criar depois do AG-00/01 sem apagar ou substituir o demo.

~~~text
apps/
  api/                       # NestJS, API e composição
  worker/                    # jobs assíncronos do monólito
  web-marketing/             # Next.js
  web-consumer/              # Next.js
  web-provider/              # Next.js
  web-admin/                 # Next.js, acesso restrito
  mobile-consumer/           # React Native + Expo
  mobile-provider/           # React Native + Expo

packages/
  api-contracts/             # OpenAPI e regras de compatibilidade
  api-client/                # gerado, não editar à mão
  design-tokens/             # tokens cross-platform
  ui-web/                    # UI web sem regra de negócio
  ui-native/                 # UI mobile sem regra de negócio
  config-eslint/
  config-typescript/
  test-support/              # fixtures fictícias

infra/
  local/                     # compose, sem segredos
  deploy/                    # IaC após escolha de cloud
  observability/

docs/
  arquitetura/
  antigravity/
~~~

## Dependências permitidas

- Apps dependem de pacotes internos públicos; nunca do src privado de outra app.
- Client deriva do contrato, mas backend ainda valida toda entrada.
- API importa módulos; UI não importa api/src/modules.
- UI web/native são separadas; compartilham tokens, não componentes incompatíveis.
- Configs compartilhadas pequenas; evitar pacote genericamente chamado shared.
- pnpm + Turborepo são candidatos do scaffold atual e devem ser revalidados.
- Node usa uma versão LTS suportada pela matriz de todos os frameworks.
- Deploy não precisa ser conjunto: apps, API e worker compilam/publicam separadamente.
