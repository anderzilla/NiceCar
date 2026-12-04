# Backend: monólito modular, SOLID e Clean Architecture

## Stack inicial proposta

TypeScript com Node.js LTS; NestJS para módulos, DI e entrada HTTP; PostgreSQL transacional; ORM isolado em adapters; REST/OpenAPI versionado como contrato inicial; worker para tarefas assíncronas. Prisma é candidato, mas deve ser validado para migrations, constraints, Decimal e limites de domínio antes da ADR.

## Estrutura por domínio

~~~text
src/modules/work-orders/
  domain/          # entidades, value objects, invariantes, policies, ports
  application/     # use cases, comandos/queries, portas necessárias
  adapters/        # banco, mensagens, storage; mapeadores ORM/domínio
  presentation/    # HTTP, DTOs, controllers, tradução de protocolo
  work-orders.module.ts  # composição Nest
~~~

Regra de dependência: presentation → application → domain; adapters implementam ports. Domain não importa Nest, Prisma, HTTP, Redis, cloud SDK ou UI. A composição concreta acontece na borda.

## SOLID aplicado

- **S:** controller traduz protocolo; use case coordena um objetivo; entidade protege invariantes.
- **O:** novo PSP/notificador substitui adapter, sem condicionais espalhadas.
- **L:** adapter substituto mantém a semântica do contrato; mock não mascara diferenças reais.
- **I:** ports pequenos conforme necessidade do caso de uso; evitar interface universal de CRUD.
- **D:** regras definem ports; detalhes de framework e banco dependem desses ports.

## Módulos de domínio sugeridos

Identity & Access; Tenants & Locations; Customers & Vehicles; Provider Directory; Service Catalog; Requests, Quotes & Appointments; Work Orders & Approvals; Dispatch & Field Service; Inventory; Workshop Finance; Subscriptions & Entitlements; Marketplace Payments & Ledger; Notifications; Reviews & Moderation; White-label; Admin & Audit.

Cada módulo é dono de dados, casos de uso, eventos, autorização e contratos. Outros módulos usam sua API pública, não seus repositories internos.

## Padrões de confiabilidade

- Casos de uso explícitos quando houver regra; leitura simples pode usar read models.
- Repositório/port apenas onde proteja consistência ou permita substituir integração.
- Transações curtas; nunca segurar lock/transação durante chamada de rede.
- Outbox transacional para evento pós-commit que não pode se perder.
- Consumidores idempotentes, retry limitado e fila de falhas visível.
- Valores como Decimal e moeda explícita; OS usa máquina única de estados.
- DTO valida formato; servidor sempre valida autorização e invariantes.

## Anti-patterns a bloquear

Domain importando decorators Nest/Prisma; controllers/use cases com SQL; service que conhece todo produto; ORM model igual a entidade de domínio; any/casts para calar erro; interfaces sem fronteira real; microserviço por tabela; event sourcing sem requisito.
