# Auditoria técnica NiceCar — baseline

**Data:** 04/12/2026  
**Escopo:** pasta de trabalho informada `G:\NiceCar` e branch `main` do GitHub.  
**Tipo:** inspeção estática e de estrutura; não houve instalação, execução, teste ou alteração de código de aplicação.

## 1. Estado do workspace local

- `G:\NiceCar` contém `codigo/`, `ia/` e `documentacao/`.
- A raiz e `codigo/` não são checkout Git (git status/branch/remote não disponíveis localmente).
- `LEIA-ME.md` descreve `codigo/` como cópia do clone GitHub e orienta substituí-la por clone. Os arquivos locais de código têm data de 28/10/2026.
- `ia/contexto/` tem especificação funcional extensa e é a fonte de regras para o MVP; `documentacao/` é material para pessoas e está fora do Git conforme a regra local.
- A documentação detalhada local não deve ser enviada como pasta `ia/`; foi consolidada e reescrita em documentos de produto apropriados em `docs/`.

## 2. GitHub examinado

Repositório público `anderzilla/NiceCar`, default branch `main`; no início da auditoria, head `5e7c3814ffa89d94030bfd6f5ef8dc5aa1f0e8d5`. Branches observadas: `main` e `chore/estrutura-inicial`. Não há checkout local para comparar alterações não publicadas.

Na árvore `main` foram encontrados arquivos de raiz de configuração/monorepo e documentação; abaixo das aplicações/pacotes há somente diretórios e placeholders `.gitkeep`:

- `apps/backend/prisma/seed/demo/.gitkeep`
- `apps/backend/src/modules/.gitkeep`
- `apps/app-oficina/.gitkeep`
- `apps/web/.gitkeep`
- `packages/shared/src/.gitkeep`
- `packages/shared/rbac/.gitkeep`
- `packages/ui/.gitkeep`
- `infra/.gitkeep`

Não foram encontrados fontes de aplicação, schema Prisma, migrations, manifests dos workspaces de app, testes, infraestrutura executável, workflow CI, OpenAPI ou arquivo RBAC executável.

## 3. Achados

| ID | Severidade | Evidência | Achado e impacto |
|---|---|---|---|
| AUD-01 | Bloqueador de entrega | Árvore GitHub em `main` contém apenas estrutura/placeholder em `apps/*` e `packages/*` | Não existe funcionalidade executável para validar; estado funcional é **não evidenciado**, não “ausente no produto real”. |
| AUD-02 | Alta | README descreve stack, `.env.example`, Docker Compose, migração, seed e comandos pnpm; esses artefatos não aparecem na árvore | Instruções de onboarding prometem passos não disponíveis. README foi ajustado para refletir estrutura planejada e baseline. |
| AUD-03 | Alta | `package.json` raiz tem apenas Turbo/Prettier e define verify; apps não possuem `package.json` | `pnpm dev/build/verify` e `scripts/verify.sh` não têm workspaces de aplicação contra os quais operar; execução não foi tentada. |
| AUD-04 | Alta | `ia/contexto/09-escopo-demo.md` define estética automotiva; visão também lista marketplace/independentes e dez segmentos | Documentos anteriores misturavam MVP e visão. Este conjunto separa demo, ecossistema e expansão. |
| AUD-05 | Alta | RN-80–83 e matriz RBAC estão descritas em arquivos locais, mas pacote RBAC e código não estão na árvore | Requisitos críticos de isolamento, valores, auditoria e permissão não são verificáveis no código. |
| AUD-06 | Alta | Regras de pagamento definem mock na demo; pagamentos de oficina diretos; marketplace é futuro | Não há PSP, webhooks ou payout encontrados; não assumir processamento real ou conformidade financeira. |
| AUD-07 | Média | ADR-02 ORM e ADR-09 APK permanecem em aberto | Confirmar ORM e distribuição móvel antes de fixar infraestrutura/dependências. |
| AUD-08 | Média | O repositório público não contém `ia/` nem `documentacao/`, coerente com separação local descrita | Atualizar regras/código de fonte exige processo de sincronização; estes docs formalizam produto sem copiar prompts/agentes privados. |

## 4. Classificação por domínio

Nenhuma capacidade da tabela abaixo pode ser classificada como implementada com base nesta árvore. “Especificado” aponta para contexto local; não significa código entregue.

| Domínio | Estado observável |
|---|---|
| Visão, demo e fluxo OS estética | Especificado localmente; código não evidenciado |
| Cliente PF/PJ, garagem e acesso de frota | Especificado localmente; código não evidenciado |
| Agenda, checklists, extras e estados | Especificado localmente; código não evidenciado |
| Estoque, caixa, DRE e comissão | Especificado localmente; código não evidenciado |
| RBAC, tenant e auditoria | Especificado localmente; implementação não evidenciada |
| Marca/white-label | planejado em RN/ADR/tarefas locais; código não evidenciado |
| marketplace independente, PSP e payouts | visão/proposta futura; código não evidenciado |
| LGPD operacional e admin interno | requisitos a completar; código/políticas não evidenciados |
| CI, testes, backup e deploy | convenções e script parcial; execução não evidenciada |

## 5. Limites e próximos passos técnicos

- Não foi feita análise de runtime, segurança dinâmica, banco real, configurações secretas, histórico não publicado, CI ou deploy.
- Não houve inspeção do conteúdo de arquivos secretos/credenciais.
- O espelho local não fornece branch, remote, status ou diff. Recriar clone correto em `G:\NiceCar\codigo` para a próxima auditoria.
- Confirmar decisões de produto em aberto no roadmap; depois decompor requisitos em tarefas e implementar por ordem com testes de aceite.
