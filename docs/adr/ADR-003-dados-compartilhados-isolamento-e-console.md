# ADR-003: Plataforma de dados compartilhada, isolamento multi-tenant e limites do Console CodeMatrix

- **Status:** Aceita (detalhes de RLS e ORM a validar antes das primeiras migrations)
- **Data:** 07/12/2026
- **Referências:** `docs/11-ESTRATEGIA-TECNICA-NICECAR.md`, `docs/seguranca/01-LIMITES-CONSOLE-E-API.md`, `ADR-NC-002`, `ADR-NC-005`, `ADR-NC-008`

## Contexto
Todas as superfícies compartilham a API central e a plataforma transacional PostgreSQL, mas o produto exige isolamento estrito entre prestadores, privacidade da identidade global do consumidor e segregação total do console interno CodeMatrix.

## Alternativas consideradas
1. **Monólito modular + PostgreSQL compartilhado com schemas por domínio, `tenant_id` obrigatório e segregação de rotas/audiências (escolhida):** simplifica transações consistentes, identidade global e auditoria na fase inicial, mantendo isolamento lógico rigoroso.
2. **Um banco físico por tenant desde o dia 1:** eleva custo operacional, complexidade de migrations e dificulta identidade global e descoberta de consumidores.
3. **Microserviços desde o início:** sobrecarga prematura de rede, deploy e consistência distribuída sem volume medido.

## Decisão
- Usar **PostgreSQL 16** (local via `infra/local/docker-compose.yml` sem serviços extras injustificados como Redis/broker nesta etapa).
- Isolar acesso a dados exclusivamente em `apps/api` e `apps/worker` (com SQLAlchemy 2 + Alembic como proposta padrão de ORM/migrations isolados em adapters).
- Segregar a API em grupos de rotas e audiências: `/api/v1/public`, `/api/v1/consumer`, `/api/v1/provider` e `/api/v1/internal`.
- Exigir `tenant_id` em toda entidade operacional de prestador, sem visibilidade cruzada padrão entre prestadores.
- Tratar `VehicleAccessGrant` como concessão explícita, mínima, datada e revogável.
- Exigir identidade corporativa própria + MFA planejado para `console-codematrix`, proibindo herança do papel de dono do prestador e exigindo concessão temporária auditada para suporte.

## Consequências e riscos
- **Positivas:** baixo custo operacional inicial com fronteiras de segurança explícitas e testáveis desde a Fase 1.
- **Riscos:** bugs de query sem filtro `tenant_id` podem causar vazamento entre tenants.
- **Mitigação:** testes negativos obrigatórios de isolamento cross-tenant, revisão de segurança e avaliação de Row-Level Security (RLS) como defesa em profundidade compatível com connection pooling.
