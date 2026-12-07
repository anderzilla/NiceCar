# ADR-001: Monorepo único com 6 superfícies separadas, API central e worker

- **Status:** Aceita
- **Data:** 07/12/2026
- **Referências:** `docs/11-ESTRATEGIA-TECNICA-NICECAR.md`, `ADR-NC-003`, `ADR-NC-007`

## Contexto
O Nice Car atende públicos com finalidades, sessões e níveis de privilégio completamente distintos: aquisição B2B, consumidor final (web e mobile), prestador completo/campo (web e mobile) e administração interna CodeMatrix. Ao mesmo tempo, todas as superfícies consomem contratos versionados de uma mesma API central.

## Alternativas consideradas
1. **Monorepo único com apps e deployments separados (escolhida):** uma árvore em `anderzilla/NiceCar` com `apps/api`, `apps/worker`, `apps/site-prestador`, `apps/site-consumidor`, `apps/painel-prestador`, `apps/console-codematrix`, `apps/app-consumidor`, `apps/app-prestador` e pacotes compartilhados mínimos (`packages/api-contracts`, `packages/design-tokens`, `packages/auth-client`, `packages/shared-utils`).
2. **Um repositório GitHub por aplicação:** aumenta isolamento de permissão Git, mas fragmenta evolução de contratos OpenAPI, dificulta revisões verticais e multiplica manutenção de CI/tooling no estágio inicial.
3. **Um único frontend multi-portal:** reduz número de apps, mas mistura bundles, origens, sessões e superfície de ataque entre público externo, tenants e administração interna.

## Decisão
Adotar **monorepo único** com **aplicações independentes** (manifestos, configurações, builds e pipelines de CI próprios) e **nomenclatura alinhada à estratégia vigente** (`site-prestador`, `site-consumidor`, `painel-prestador`, `console-codematrix`, `app-consumidor`, `app-prestador`, `api`, `worker`).

## Consequências e riscos
- **Positivas:** contratos OpenAPI e consumidores evoluem de forma coordenada; deploys continuam independentes por aplicação; console interno mantém isolamento de origem e build.
- **Riscos:** crescimento de tempo de CI e risco de importações indevidas entre apps.
- **Mitigação:** jobs independentes no GitHub Actions, filtro por pacotes afetados e proibição estrita de importação de `src/` privado entre apps.

## Critério de revisão
Extrair um app ou serviço para repositório separado apenas quando escala de equipe, compliance ou cadência de release justificar o custo de coordenação.
