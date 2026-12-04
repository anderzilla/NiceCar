# Visão do sistema e plataformas

~~~mermaid
flowchart LR
  Consumer[Consumidor] --> CW[Web consumidor]
  Consumer --> CA[App consumidor]
  Provider[Oficina / prestador] --> PW[Web prestador]
  Provider --> PA[App operação]
  Staff[Equipe NiceCar] --> Admin[Console admin]
  Public[Visitantes] --> Marketing[Marketing e páginas públicas]
  CW --> API[API NiceCar]
  CA --> API
  PW --> API
  PA --> API
  Admin --> API
  Marketing --> API
  API --> DB[(PostgreSQL)]
  API --> S3[(Object storage privado)]
  API --> Outbox[Outbox / fila]
  Outbox --> Worker[Worker]
  Worker --> Providers[PSP / e-mail / push / fiscal]
~~~

## Aplicações e deployment

| Aplicação | Responsabilidade | Deploy |
|---|---|---|
| web-marketing | aquisição e páginas públicas | independente |
| web-consumer | conta, garagem, pedidos, agenda, aprovações e histórico | independente |
| web-provider | equipe, catálogo, agenda, OS e operação | independente |
| web-admin | suporte, moderação, billing e configuração interna | independente, restrito |
| mobile-consumer | experiência nativa do consumidor | bundle iOS/Android próprio |
| mobile-provider | execução em oficina/campo e despacho | bundle iOS/Android próprio |
| api | regras, autorização, persistência e contratos | independente |
| worker | jobs e integrações assíncronas do mesmo backend modular | processo independente |

Os aplicativos móveis são a direção alvo; a ordem de lançamento pode ser validada por pesquisa. Tokens, contratos e utilitários neutros podem ser compartilhados. Sessões, permissões, estado e dependências de cada público não.

## Limites

- PostgreSQL é privado à API; frontends não acessam o banco.
- Cada módulo possui seus dados e contratos; nenhum módulo escreve nas tabelas de outro.
- Monólito modular primeiro reduz custo operacional e ajuda a descobrir limites reais.
- Extrair serviço exige justificativa de escala, disponibilidade, regulação, segurança ou ownership de equipe.
- API é a fonte de verdade do negócio; BFFs só fazem composição de interface, sem duplicar regras.
- Segurança de tenant e autorização são aplicadas no servidor, nunca só na navegação.
