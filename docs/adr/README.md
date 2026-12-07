# Architecture Decision Records (ADRs) — Nice Car

Este diretório registra as decisões arquiteturais formais do projeto, incluindo contexto, alternativas avaliadas, consequências, riscos e critérios de revisão. Decisões rejeitadas ou superadas nunca são apagadas: recebem status `Superada` e apontam para a ADR substituta.

| ID | Título | Status | Relação com ADR-NC |
|---|---|---|---|
| [ADR-001](ADR-001-monorepo-e-separacao-superficies.md) | Monorepo único com 6 superfícies separadas, API central e worker | Aceita | ADR-NC-001, ADR-NC-003, ADR-NC-007 |
| [ADR-002](ADR-002-stack-python-nextjs-react-native.md) | Stack poliglota: Python (FastAPI) no backend/worker, Next.js na web, React Native (Expo) no mobile | Aceita (FastAPI adotado no scaffold; ORM a confirmar na Fase 1 de código) | ADR-NC-004, ADR-NC-006 |
| [ADR-003](ADR-003-dados-compartilhados-isolamento-e-console.md) | PostgreSQL compartilhado com isolamento lógico por tenant/domínio e segregação do Console CodeMatrix | Aceita | ADR-NC-002, ADR-NC-005, ADR-NC-008 |
| [ADR-004](ADR-004-modulos-entitlements-e-livros-financeiros.md) | Núcleo B2B + 10 módulos verticais por entitlement e separação estrita de livros financeiros | Aceita | `docs/11-ESTRATEGIA-TECNICA-NICECAR.md` |
| [ADR-005](ADR-005-hospedagem-web-e-decisoes-pendentes.md) | Hospedagem web Next.js, provedores externos, OIDC/MFA e itens pendentes de decisão humana | Em aberto (Proposta) | ADR-NC-004, ADR-NC-009, ADR-NC-010 |
