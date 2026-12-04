# Qualidade, estabilidade e operação

## Testes por camada

| Camada | Validação |
|---|---|
| Unitário | invariantes de domínio, use cases, permissões e erros |
| Integração | PostgreSQL isolado, transação, constraints, migrations e RLS se usado |
| Contrato | compatibilidade OpenAPI e client/server |
| E2E web | jornadas críticas por papel, tenant e viewport |
| E2E mobile | instalação, permissões, câmera, upload retomado e sessão |
| Segurança | tenant cruzado, IDOR, RBAC, rate limit, webhook, upload e PII |
| Resiliência | retry, timeout, outage PSP/storage, worker duplicado e outbox |
| Performance | p95 e concorrência definidos com produto e carga esperada |

Percentual de cobertura sozinho não define qualidade.

## CI/CD e mudanças

PR verifica format/lint, typecheck estrito, testes relevantes, contrato, boundaries arquiteturais, segredos/dependências e build dos apps afetados. Main exige checks e revisão. Migration é testada com banco limpo e versão anterior; deploy usa rollout/health check e rollback compatível. Configuração de produção separada e com permissões mínimas.

## Confiabilidade

Timeouts em chamadas externas; retry limitado e só em operações idempotentes; outbox/worker deduplicável e fila de falhas visível; pool DB dimensionado; backup cifrado com restore testado; runbook de incidente. Definir SLO após conhecer jornada, custo e capacidade.

## Observabilidade

OpenTelemetry para logs, métricas e traces correlacionados, com backend vendor-neutral escolhido separadamente. Instrumentar API, workers e frontends, redigindo PII, finanças, tokens e headers sensíveis. Dashboards: latência/erro por rota, dependências, fila, DB/pool, webhooks, upload e funis críticos.

## Definition of Done

Critério de aceite observado; testes aplicáveis aprovados; autorização/tenant revisados; sem imports proibidos; migration/rollback revisados; logs/métricas/alertas necessários; documentação e runbook atualizados; diff sem segredo. Produção exige ainda restore, incidente, piloto e revisão de segurança/privacidade.
