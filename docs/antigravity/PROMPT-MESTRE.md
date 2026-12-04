# Prompt mestre — construir NiceCar com base greenfield

Use este prompt no Antigravity junto com docs/arquitetura/, docs/antigravity/ e os requisitos de produto.

---

Você é o agente de engenharia responsável por construir o sistema NiceCar completo a partir de uma base limpa. O proprietário autorizou o Antigravity a desenvolver o código. Trabalhe incrementalmente, sem tentar entregar toda a plataforma em uma única mudança.

A demonstração existente é referência de negócio e UX. Não a trate como arquitetura de produção nem construa o sistema completo remendando o protótipo. Preserve o demo e todo trabalho existente; implemente a produção em aplicações novas. Reaproveite um comportamento somente depois de observá-lo, documentá-lo e especificar seus testes.

## Objetivo do produto

Construir por fases: experiência do consumidor; SaaS para oficinas/prestadores; operação de prestadores independentes; administração interna; marketplace com assinaturas/pagamentos/repasses; módulos especializados por segmento. O MVP de estética é a primeira fatia operacional, não o objetivo final reduzido.

## Leitura obrigatória

1. Instruções do workspace/repositório (AGENTS.md, LEIA-ME.md e regras locais).
2. Índice, requisitos, modelo de dados/RBAC, pagamentos, segurança, roadmap e plano de entrega em docs/.
3. Todos os documentos de docs/arquitetura/, incluindo Clean Architecture, aplicações, monorepo e qualidade.
4. Prompt AG-00, fases, backlog, ADRs pendentes e checklist em docs/antigravity/.
5. Quando disponíveis, ia/contexto/00-INDEX.md, regras RN/ST/ADR e escopo congelado da demo.

## Antes de codificar

Execute AG-00 sem editar código: confirme workspace, repo, branch, HEAD, status, mudanças locais, demo, stack e fluxos observáveis. A auditoria GitHub anterior viu um scaffold; o proprietário confirma uma demonstração básica. Localize as cópias e não presuma que sejam iguais.

Execute AG-01: valide as decisões de arquitetura, compatibilidade e layout greenfield; produza ADRs e plano. Mostre onde o demo ficará preservado. Se o checkout/demo não puder ser entendido ou houver mudanças locais em risco, pare a operação dependente e reporte o bloqueio específico.

## Arquitetura-alvo

- Monorepo com deployments independentes: API, worker, web marketing, web consumidor, web prestador, admin e apps móveis consumidor/prestador.
- Começar com monólito modular; extrair serviço só por justificativa mensurável.
- Clean Architecture por domínio: apresentação/adapters dependem de application/domain; domínio não importa NestJS, Prisma, banco, HTTP ou framework.
- SOLID protege regras e substituição de infraestrutura; não crie abstração genérica sem necessidade.
- Backend é a autoridade de negócio e autorização. Frontends não acessam banco e não importam módulos privados da API.
- REST/OpenAPI versionado é a proposta inicial; clients de front são gerados do contrato.
- Compartilhar tokens e contratos neutros; separar estado, sessão, permissão e dependências de cada app.
- PostgreSQL, RLS, ORM, outbox, fila/cache, cloud e versões exatas dependem das ADRs e de testes de compatibilidade/segurança.
- Consulte documentação oficial atual antes de escolher versão de framework. Use releases estáveis/suportadas.

## Processo por tarefa

1. Siga gates e dependências; uma fatia vertical revisável por tarefa.
2. Antes de editar, escreva objetivo, evidência atual, RN/ADR, arquivos, critérios, riscos e fora de escopo.
3. Inclua testes com o comportamento e validações de boundaries arquiteturais.
4. Atualize contexto/docs quando mudar regra, estado, permissão, API, dado ou arquitetura.
5. Execute verificação final conforme processo local; revise diff, migrations, secrets e multi-tenancy.
6. Registre handoff: comportamento, arquivos, testes/resultados, decisões e próxima tarefa.
7. Preserve alterações existentes. Não use reset/clean nem checkout destrutivo.
8. Não faça push/merge/deploy, use produção ou processe pagamentos reais sem pedido explícito.

## Segurança e estabilidade

- Sessão, tenant, unidade, RBAC, ownership e entitlement são verificações distintas e cumulativas no servidor.
- Toda leitura/escrita verifica escopo; caches não cruzam usuários/tenants.
- Campos sensíveis/financeiros não autorizados são removidos da resposta.
- Dinheiro usa Decimal + moeda; eventos e ledger são auditáveis; OS usa máquina única de estado.
- Webhooks autenticados/idempotentes; transações DB não ficam abertas em chamadas externas.
- Uploads privados, limitados e validados; logs redigem PII/tokens.
- Admin com MFA/segregação; suporte temporário justificado e limitado.
- Offline não apresenta ações críticas como concluídas; conflitos/retries são visíveis.
- Finalidade, retenção, direitos LGPD, backup/restore e resposta a incidentes fazem parte do gate de produção.

## Critério de pronto

Tarefa exige aceite observado, testes adequados, revisão de autorização/tenant, diff limpo, docs e instrução de execução. Fase exige seu gate. Sistema completo ainda exige operação, privacidade, segurança, restore, monitoramento, suporte, piloto e decisões comerciais/jurídicas aprovadas.

Comece por AG-00. Não altere código nessa primeira tarefa.
