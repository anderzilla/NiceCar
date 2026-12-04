# NiceCar

SaaS para operação de estabelecimentos automotivos, com gestão web, PWA de operação e portal do cliente. O produto tem uma visão de ecossistema mais ampla, documentada em [docs/00-INDICE-E-ESCOPO.md](docs/00-INDICE-E-ESCOPO.md). A demonstração existente é uma referência inicial; o sistema completo ainda precisa ser desenvolvido por etapas.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `apps/backend` | API (estrutura planejada: NestJS + Prisma + PostgreSQL) |
| `apps/web` | Gestão e portal do cliente (estrutura planejada: Next.js) |
| `apps/app-oficina` | PWA de operação (estrutura planejada: Vite + React) |
| `packages/shared` | Contratos e tipos compartilhados |
| `packages/ui` | Componentes compartilhados |
| `infra` | Infraestrutura e ambientes |
| `docs` | Requisitos, arquitetura, auditoria, roadmap e execução assistida |

A estrutura de aplicação atual deve ser conferida antes de cada execução. Consulte [auditoria técnica](docs/09-AUDITORIA-TECNICA.md) e revalide o demo no workspace correto.

## Documentação e implementação

Comece pelo [índice e escopo](docs/00-INDICE-E-ESCOPO.md). O [plano de entregas](docs/10-PLANO-DE-ENTREGAS.md) separa documentação, código, infraestrutura e testes. O [pacote Antigravity](docs/antigravity/README.md) contém o prompt mestre, a sequência de fases, tarefas, decisões pendentes e critérios de aceite.

## Começando

Os comandos de instalação e execução dependem dos manifests e serviços efetivamente presentes no checkout. Siga a documentação de execução depois da revalidação do ambiente; não presuma que o scaffold esteja pronto para rodar.
