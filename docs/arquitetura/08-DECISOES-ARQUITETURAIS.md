# ADRs propostas e decisões técnicas pendentes

As linhas abaixo são propostas, não decisões aprovadas. AG-01 deve comparar alternativas com requisitos, equipe, custo e hosting.

| ID | Proposta inicial | Estado |
|---|---|---|
| ADR-NC-001 | Base de produção greenfield; demo permanece referência preservada | Proposta |
| ADR-NC-002 | Monólito modular antes de microserviços | Proposta |
| ADR-NC-003 | Monorepo com deploy separado por app/API/worker | Proposta |
| ADR-NC-004 | TypeScript/NestJS com Clean Architecture por domínio | Proposta |
| ADR-NC-005 | PostgreSQL; ORM isolado em adapters | Proposta |
| ADR-NC-006 | REST/OpenAPI versionado e client gerado | Proposta |
| ADR-NC-007 | Next.js web; React Native/Expo para apps móveis | Proposta |
| ADR-NC-008 | Memberships + escopo; RLS opcional após validação de pooling | Proposta |
| ADR-NC-009 | Outbox + worker; sem broker distribuído inicialmente | Proposta |
| ADR-NC-010 | OpenTelemetry para sinais correlacionados | Proposta |

## Decisões humanas por gate

Cloud/região/orçamento; OIDC e MFA; PostgreSQL managed/self-hosted e RLS; Prisma ou outra estratégia de persistência; dois apps móveis ou app único; requisitos offline, push, localização e lojas; PSP/fees/payout; CI/CD/observabilidade/SLO; políticas LGPD de finalidade/retenção; unidades e franquias.

Para cada ADR: contexto, opções, decisão, consequência, riscos e revisão. Se rejeitada, crie ADR substituta; não apague histórico.

## Referências oficiais consultadas

- [Node.js releases e LTS](https://nodejs.org/en/about/previous-releases)
- [NestJS modules](https://docs.nestjs.com/modules)
- [Next.js App Router guides](https://nextjs.org/docs/app/guides)
- [Next.js data security](https://nextjs.org/docs/app/guides/data-security)
- [React Native: setup e frameworks](https://reactnative.dev/docs/environment-setup)
- [Expo core concepts](https://docs.expo.dev/core-concepts/)
- [PostgreSQL Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- [OpenTelemetry overview](https://opentelemetry.io/docs/what-is-opentelemetry/)
