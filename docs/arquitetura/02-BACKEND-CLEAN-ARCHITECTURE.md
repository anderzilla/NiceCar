# Backend: Python modular, SOLID e Clean Architecture

## Stack confirmada e proposta

A linguagem do backend central é Python. FastAPI é o framework candidato para a primeira ADR; deve ser validado com a equipe de execução, estratégia de autenticação, tarefas assíncronas, contratos OpenAPI e operação antes do scaffold. PostgreSQL é a proposta de banco transacional; a camada ORM e migrations deve ficar isolada em adapters. REST/OpenAPI versionado é o contrato inicial a avaliar. O worker de tarefas de negócio também é Python.

Não criar API de negócio em Node/Nest. O frontend Next.js pode depender de Node.js para seu próprio desenvolvimento/build/runtime, conforme o modo de renderização. Essa dependência não altera a linguagem nem a fronteira da API central.

## Estrutura por domínio

~~~text
apps/api/src/nicecar/
  modules/work_orders/
    domain/          # entidades, value objects, invariantes, policies, ports
    application/     # casos de uso e portas requeridas
    adapters/        # banco, mensagens, storage e provedores
    presentation/    # HTTP, schemas, rotas e tradução de protocolo
  bootstrap/         # composição concreta da aplicação
~~~

A estrutura física final deve ser validada por AG-NC-02/AG-NC-03 e registrada em ADR. Regra de dependência: presentation → application → domain; adapters implementam ports definidos para as necessidades da aplicação/domínio. Domain não importa FastAPI, ORM, HTTP, Redis, cloud SDK ou UI. A composição concreta acontece na borda.

## SOLID aplicado

- **S:** rota traduz protocolo; caso de uso coordena um objetivo; entidade protege invariantes.
- **O:** novo PSP/notificador substitui adapter, sem condicionais espalhadas.
- **L:** adapter substituto mantém semântica do contrato; mock não mascara diferenças reais.
- **I:** ports pequenos conforme necessidade do caso de uso; evitar interface universal de CRUD.
- **D:** regras definem ports; detalhes de framework e banco dependem desses ports.

## Módulos de domínio sugeridos

Identity & Access; Tenants & Locations; Customers & Vehicles; Provider Directory; Service Catalog; Requests, Quotes & Appointments; Work Orders & Approvals; Dispatch & Field Service; Inventory; Workshop Finance; Subscriptions & Entitlements; Marketplace Payments & Ledger; Notifications; Reviews & Moderation; White-label; Admin & Audit.

Cada módulo é dono de dados, casos de uso, eventos, autorização e contratos. Outros módulos usam sua API pública, não seus repositories internos.

## Padrões de confiabilidade

- Casos de uso explícitos quando houver regra; leitura simples pode usar read models.
- Port/repository apenas onde proteja consistência ou permita substituir integração.
- Transações curtas; nunca segurar lock/transação durante chamada de rede.
- Outbox transacional para evento pós-commit que não pode se perder.
- Consumidores idempotentes, retry limitado e fila de falhas visível.
- Valores como Decimal e moeda explícita; OS usa máquina única de estados.
- Schemas validam formato; servidor sempre valida autorização e invariantes.

## Anti-patterns a bloquear

Domain importando FastAPI/ORM; rotas/use cases com SQL; serviço que conhece todo produto; modelo ORM igual a entidade de domínio sem mapeamento quando isso mistura responsabilidades; Any/casts para calar erro; interfaces sem fronteira real; microserviço por tabela; event sourcing sem requisito; regra crítica duplicada no Next.js/mobile.
