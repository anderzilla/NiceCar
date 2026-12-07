# ADR-004: Núcleo B2B + 10 módulos verticais por entitlement e separação de livros financeiros

- **Status:** Aceita
- **Data:** 07/12/2026
- **Referências:** `docs/11-ESTRATEGIA-TECNICA-NICECAR.md`, `docs/comercial/01-INVENTARIO-BLOQUEIOS.md`

## Contexto
O Nice Car precisa atender prestadores automotivos de dez segmentos distintos sem multiplicar codebases, além de operar duas linhas de negócio distintas (SaaS B2B e Serviços Emergenciais B2C) e suportar futuramente um marketplace opcional.

## Alternativas consideradas
1. **Núcleo B2B genérico + 10 módulos verticais por composição e entitlement + 3 livros financeiros segregados (escolhida):** evita duplicação de código por segmento e impede mistura contábil/fiscal.
2. **Forks ou aplicações separadas por segmento automotivo:** gera 10x custo de manutenção e quebra a proposta de prestadores multisserviço.
3. **Livro financeiro único:** cria risco fiscal, contábil e de conciliação entre receita SaaS, cobrança emergencial e caixa privado das oficinas.

## Decisão
- Implementar o **núcleo B2B** de forma agnóstica de segmento e habilitar capacidades dos 10 segmentos exclusivamente via **módulos de domínio + entitlements server-side** (cumulativos com RBAC).
- Desativação de módulo bloqueia novas operações daquele módulo sem apagar histórico.
- Manter **livros financeiros e modelos contábeis estritamente separados** para:
  1. Assinatura SaaS CodeMatrix;
  2. Operação Emergencial Nice Car (cobrança direta ao consumidor e liquidação ao parceiro);
  3. Caixa/contas gerenciais cobrados diretamente pelos prestadores completos;
  4. Eventual marketplace futuro (após parecer jurídico/fiscal/PSP).
- Usar sempre precisão decimal exata (`Decimal` / `NUMERIC`), ledger append-only com reversões explícitas e idempotência.

## Consequências e riscos
- **Positivas:** escalabilidade de catálogo sem explosão de repositórios; clareza contábil e fiscal.
- **Riscos:** cobrança real ativada antes da definição jurídica/fiscal da operação emergencial.
- **Mitigação:** bloqueio explícito (`BLK-01` a `BLK-04`) impede ativação de cobrança real até aprovação formal; ambiente local e homologação inicial operam com providers Mock.
