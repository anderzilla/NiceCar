# ADR-005: Hospedagem web Next.js, serviços futuros e decisões técnicas em aberto

- **Status:** Em aberto (Proposta)
- **Data:** 07/12/2026
- **Referências:** `docs/arquitetura/08-DECISOES-ARQUITETURAIS.md`, `docs/comercial/01-INVENTARIO-BLOQUEIOS.md`

## Contexto
Para evoluir do scaffold para ambientes de homologação e produção, algumas decisões de infraestrutura e serviços gerenciados dependem de escolha comercial, orçamento e acesso a contas externas.

## Itens em aberto e proposta inicial
1. **Hospedagem das aplicações Next.js (`ADR-NC-004`):**
   - *Opção A (Proposta):* `site-prestador` pode usar geração estática/ISR; `site-consumidor`, `painel-prestador` e `console-codematrix` usam runtime Node.js gerenciado exclusivamente como camada de apresentação web (sem lógica de negócio ou acesso a banco).
   - *Opção B:* Exportação estática (`output: "export"`) em todos os sites, abrindo mão de recursos SSR/middleware dinâmicos do Next.js.
2. **Provedor Cloud e PostgreSQL gerenciado:** a definir (ex.: AWS, GCP ou Azure com região no Brasil) antes de criar IaC em `infra/deploy/`.
3. **Provedor de Identidade / SSO e MFA:** necessário para `console-codematrix` antes de qualquer ambiente compartilhado com dados reais.
4. **Redis / filas / Object Storage:** não adicionados ao `infra/local/docker-compose.yml` nesta preparação por não haver requisito ativo no scaffold; `apps/worker` parte do padrão **Outbox sobre PostgreSQL** (`ADR-NC-009`), introduzindo Redis/broker apenas mediante necessidade medida.
5. **Observabilidade (`ADR-NC-010`):** OpenTelemetry proposto para instrumentação correlacionada quando os casos de uso forem implementados.

## Consequências
Nenhuma conta paga, recurso cloud, domínio ou credencial externa foi criada nesta preparação. O scaffold local funciona 100% offline/local com `uv`, `corepack pnpm` e PostgreSQL via Docker Compose quando necessário.
