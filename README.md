# NiceCar

SaaS para operação de estabelecimentos automotivos, com gestão web, PWA de operação e portal do cliente. O produto tem uma visão de ecossistema mais ampla, documentada em [docs/00-INDICE-E-ESCOPO.md](docs/00-INDICE-E-ESCOPO.md). O escopo da demo permanece focado em estética automotiva até decisão explícita em contrário.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `apps/backend` | API (estrutura planejada: NestJS + Prisma + PostgreSQL) |
| `apps/web` | Gestão e portal do cliente (estrutura planejada: Next.js) |
| `apps/app-oficina` | PWA de operação (estrutura planejada: Vite + React) |
| `packages/shared` | Contratos e tipos compartilhados |
| `packages/ui` | Componentes compartilhados |
| `infra` | Infraestrutura e ambientes |
| `docs` | Requisitos, decisões de produto, arquitetura, auditoria e plano de entrega |

A estrutura atual é um esqueleto. Consulte [auditoria técnica](docs/09-AUDITORIA-TECNICA.md) para o estado observado no repositório.

## Documentação

Comece pelo [índice e escopo](docs/00-INDICE-E-ESCOPO.md). O [plano de entregas](docs/10-PLANO-DE-ENTREGAS.md) separa documentação, código, infraestrutura e testes.

## Começando

Os comandos de instalação e execução só ficam prontos quando a aplicação, os manifests dos workspaces e os arquivos de infraestrutura forem entregues. Não há, no estado auditado, aplicação executável nem ambiente de demonstração configurado.

## Verificação

O script `scripts/verify.sh` descreve a verificação planejada. A execução depende dos pacotes de aplicação e testes, ainda ausentes no repositório auditado.
