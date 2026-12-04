# NiceCar

SaaS para operação de estabelecimentos automotivos, com gestão web, PWA de operação e portal do cliente. O produto tem uma visão de ecossistema mais ampla, documentada em [docs/00-INDICE-E-ESCOPO.md](docs/00-INDICE-E-ESCOPO.md). A demonstração existente é uma referência inicial; o sistema completo ainda precisa ser desenvolvido por etapas.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| apps/api | API central em Python (framework a confirmar por ADR) |
| apps/worker | Jobs assíncronos em Python |
| apps/web-* | Marketing, consumidor, prestador e admin com Next.js/React |
| apps/mobile-* | Apps móveis de consumidor/prestador com React Native |
| packages/* | Contratos, client gerado, tokens e configurações compartilháveis |
| infra | Ambientes, deploy e observabilidade |
| docs | Requisitos, arquitetura, auditoria e execução assistida |

A arquitetura web Next.js pode usar Node.js na ferramenta de desenvolvimento/build e, conforme renderização e hospedagem, no runtime web. Isso não cria um backend de negócio em Node: a API central e os jobs são Python. Consulte [ADRs](docs/arquitetura/08-DECISOES-ARQUITETURAIS.md).

A estrutura de aplicação atual deve ser conferida antes de cada execução. Consulte [auditoria técnica](docs/09-AUDITORIA-TECNICA.md) e revalide o demo no workspace correto.

## Documentação e implementação

Comece pelo [índice e escopo](docs/00-INDICE-E-ESCOPO.md). O [plano de entregas](docs/10-PLANO-DE-ENTREGAS.md) separa documentação, código, infraestrutura e testes. O [pacote Antigravity](docs/antigravity/README.md) contém o prompt mestre, a sequência de fases, tarefas, decisões pendentes e critérios de aceite. Os [agentes especializados](docs/agents/README.md) apoiam produto, arquitetura, desenvolvimento, UX, testes e operação.

## Começando

Os comandos de instalação e execução dependem dos manifests e serviços efetivamente presentes no checkout. Siga a documentação de execução depois da revalidação do ambiente; não presuma que o scaffold esteja pronto para rodar.
