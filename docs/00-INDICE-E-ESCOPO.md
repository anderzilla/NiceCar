# NiceCar — índice documental e escopo consolidado

**Consolidado em:** 04/12/2026  
**Estado:** documentação de produto e plano; não comprova funcionalidades implementadas.

## Como ler estes documentos

| Documento | Conteúdo |
|---|---|
| [01 — visão e fluxos](01-VISAO-PRODUTO-E-FLUXOS.md) | Visão do ecossistema e jornadas por público |
| [02 — arquitetura, módulos e comercial](02-ARQUITETURA-MODULOS-E-MODELO-COMERCIAL.md) | Diretrizes de arquitetura, segmentos e modelo comercial |
| [03 — requisitos funcionais](03-REQUISITOS-FUNCIONAIS.md) | Requisitos organizados por domínio e critérios |
| [04 — dados, arquitetura e acesso](04-MODELO-DADOS-E-RBAC.md) | Fronteiras, modelo conceitual, equipe e permissões |
| [05 — módulos e assinaturas](05-MODULOS-COMERCIAL-E-ASSINATURAS.md) | Núcleo, dez segmentos, planos e regras em aberto |
| [06 — pagamentos e repasses](06-PAGAMENTOS-E-REPASSES.md) | Separação SaaS, pagamento automotivo, ledger e payout |
| [07 — administração, segurança e LGPD](07-ADMIN-SEGURANCA-E-LGPD.md) | Console, controles, dados pessoais e governança |
| [08 — roadmap, riscos e testes](08-ROADMAP-RISCOS-E-TESTES.md) | Fases, riscos e estratégia de validação |
| [09 — auditoria técnica](09-AUDITORIA-TECNICA.md) | Evidências verificadas no checkout e no GitHub |
| [10 — plano de entregas](10-PLANO-DE-ENTREGAS.md) | Entregáveis separados entre docs, código, infraestrutura e testes |

## Escopo em camadas

Para conciliar decisões de momentos diferentes, o NiceCar é descrito em três camadas:

1. **Demo/MVP especificado:** gestão de oficinas de estética automotiva. O arquivo de escopo congelado é `ia/contexto/09-escopo-demo.md`; inclui autenticação/RBAC, clientes PF/PJ e veículos, catálogo, OS, checklists, extras aprovados, portal, estoque, financeiro básico, auditoria e aparência/white-label demonstrativo. Gateway e NF são mocks. A demonstração principal é uma oficina de estética.
2. **Visão do produto:** ecossistema com consumidor, prestador completo, prestador independente de serviço rápido e administração NiceCar. Inclui marketplace, conta do consumidor, histórico veicular compartilhado com autorização e pagamentos de serviços rápidos. É visão de produto, não escopo já entregue.
3. **Expansão por segmentos:** Lavacar, Estética, Martelinho, Autoelétrica, Mecânica nacional, Mecânica importados, Mecânica de elétricos, Borracharia, Performance e Mecânica de luxo. São oportunidades de segmentação da plataforma; a existência de um nome na lista não significa aprovação, implementação ou compromisso de lançamento no MVP.

A arquitetura deve permitir evolução sem replicar o núcleo, mas só deve ativar novos fluxos após validar demanda, segurança, operação e critérios de aceite.

## Estado das decisões

- **Base de regras para a demo:** `ia/contexto/02-regras-negocio.md`, IDs RN-xx; estados: `03-estados-os.md`, IDs ST-xx; permissões: `04-rbac.md`; decisões arquiteturais: `08-decisoes.md`, ADR-xx.
- **Planejamento humano:** os documentos existentes em `docs/01` e `docs/02` preservam a visão mais ampla.
- **Conflitos/pendências:** pagamentos marketplace, entidade consumidor global, fronteira dos dados entre oficinas, adesão dos dez módulos e condições comerciais precisam de aprovação explícita. Estão marcados como proposta ou decisão em aberto nos documentos.
- **Evidência de código:** somente o que foi encontrado no repositório é chamado de implementado. Ver auditoria.

## Vocabulário de estado

- **Confirmado no contexto:** regra escrita como regra de negócio do MVP; ainda requer código e teste para ser considerado implementado.
- **Planejado:** aparece em roadmap, backlog ou tarefa ainda não concluída.
- **Proposta:** recomendação arquitetural/comercial aguardando validação.
- **Não evidenciado:** não encontrado no código acessível durante a auditoria.
- **Implementado e validado:** exige código presente e evidência de verificação; nenhum fluxo funcional atingiu este estado nesta auditoria.

## Fonte, escopo e precedência

1. Evidência no código/ambiente prova estado de implementação.
2. Regras RN/ST/ADR no contexto local descrevem o MVP de estética e suas decisões.
3. Decisões aprovadas em conversas definem visão e política comercial; propostas permanecem identificadas como tal.
4. Este conjunto documental consolida os itens acima e não transforma recomendação em decisão.
