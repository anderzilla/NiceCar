# ADRs propostas e decisões técnicas

As linhas abaixo registram a direção definida e as validações que ainda precisam ocorrer. O Antigravity não deve tratar proposta como implementação pronta.

| ID | Decisão/direção | Estado |
|---|---|---|
| ADR-NC-001 | Base de produção greenfield; demo permanece referência preservada | Direção confirmada |
| ADR-NC-002 | Monólito modular antes de microserviços | Proposta |
| ADR-NC-003 | Monorepo com deploy separado por app/API/worker | Proposta |
| ADR-NC-004 | Backend central escrito em Python; FastAPI candidato. Web com Next.js/React; mobile com React Native | Linguagens/frameworks principais confirmados; FastAPI a validar |
| ADR-NC-005 | PostgreSQL; ORM isolado em adapters | Proposta |
| ADR-NC-006 | REST/OpenAPI versionado e client gerado | Proposta |
| ADR-NC-007 | Separar experiências web e mobile por público; compartilhar API Python | Direção confirmada |
| ADR-NC-008 | Memberships + escopo; RLS opcional após validação de pooling | Proposta |
| ADR-NC-009 | Outbox + worker Python; sem broker distribuído inicialmente | Proposta |
| ADR-NC-010 | OpenTelemetry para sinais correlacionados | Proposta |

## Fronteira Python e Next.js

A API central, casos de uso e jobs de negócio serão Python. As aplicações web serão Next.js com React e usarão a API Python; apps nativos serão React Native e usarão a mesma API. Não criar NestJS nem uma API de negócio paralela em Node.

**Nota de compatibilidade:** Next.js requer Node.js para desenvolvimento e build. Recursos server-side dinâmicos e a hospedagem padrão usam runtime Node; exportação estática dispensa servidor Node em produção, mas limita recursos de servidor. Como o NiceCar prevê aplicações autenticadas e dinâmicas, a equipe precisa decidir em ADR se aceita Node apenas como runtime de apresentação do Next.js ou se restringe algumas superfícies à exportação estática. Esta decisão não muda Python como backend de negócio.

## Decisões humanas/validações por gate

Framework Python e experiência da equipe; cloud/região/orçamento; OIDC e MFA; PostgreSQL managed/self-hosted e RLS; ORM/migrations; dois apps móveis ou app único; requisitos offline, push e localização; PSP/fees/payout; CI/CD/observabilidade/SLO; políticas LGPD de finalidade/retenção; unidades e franquias; renderização e hospedagem das apps Next.js.

Para cada ADR: contexto, opções, decisão, consequência, riscos e revisão. Se rejeitada, crie ADR substituta; não apague histórico.

## Referências oficiais

- [FastAPI — aplicações maiores](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [Python — documentação oficial](https://docs.python.org/3/)
- [Next.js — requisito mínimo de Node.js e instalação](https://nextjs.org/docs/app/getting-started/installation)
- [Next.js — exportação estática e limitações](https://nextjs.org/docs/app/guides/static-exports)
- [Next.js — opções de deploy](https://nextjs.org/docs/app/getting-started/deploying)
- [React Native — setup e frameworks](https://reactnative.dev/docs/environment-setup)
- [Expo — conceitos principais](https://docs.expo.dev/core-concepts/)
- [PostgreSQL — Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- [OpenTelemetry — visão geral](https://opentelemetry.io/docs/what-is-opentelemetry/)
