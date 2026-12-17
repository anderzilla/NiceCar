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
| [09 — auditoria técnica](09-AUDITORIA-TECNICA.md) | Evidências verificadas no workspace e GitHub |
| [10 — plano de entregas](10-PLANO-DE-ENTREGAS.md) | Entregáveis separados entre docs, código, infraestrutura e testes |
| [11 — estratégia e arquitetura NiceCar](11-ESTRATEGIA-TECNICA-NICECAR.md) | Plano consolidado de negócio, superfícies, operação, dados, riscos e fases |
| [12 — planejamento estratégico de execução](12-PLANO-ESTRATEGICO-EXECUCAO-NICECAR.md) | Plano 2 para lançamento fechado, salvaguardas do Plano 1 e preparação posterior do Plano 3 |
| [13 — checklist de produção e independência futura](13-CHECKLIST-PRODUCAO-E-FUTURA-INDEPENDENCIA-NICECAR.md) | Live test de produção e preparação documental para possível separação futura |
| [14 — identidade visual e fluxos](14-IDENTIDADE-VISUAL-E-FLUXOS-NICECAR.md) | Direção visual, protótipos, jornadas e pacote de identidade |
| [Fluxograma editável](FLUXOGRAMA-NICECAR.drawio) | Visão geral editável no diagrams.net |
| [Como editar o fluxograma](COMO-EDITAR-FLUXOGRAMA-NICECAR.md) | Instruções para abrir, editar e exportar o diagrama |
| [Fundamentos visuais](design-system-foundations.md) | Tokens e princípios de interface por público |
| [Blueprint de arquitetura](arquitetura/README.md) | Arquitetura greenfield, Python, Next.js/React, mobile, Clean Architecture e qualidade |
| [Agentes e princípios de UX](agents/README.md) | Papéis Antigravity e orientação de usabilidade para públicos automotivos |
| [Pacote Antigravity](antigravity/README.md) | Prompt vigente, fases, backlog e critérios de aceite |

## Direção tecnológica vigente

Backend de negócio e jobs em Python; aplicações web Next.js com React; aplicativos móveis React Native. Uma API Python central atende as diferentes superfícies. FastAPI é framework candidato, ainda sujeito à validação em ADR. Next.js precisa de Node.js para desenvolvimento/build e pode requerer runtime web, dependendo da hospedagem; isso não significa backend de negócio em Node. A decisão de hospedagem da web segue pendente na ADR-NC-004.

## Escopo em camadas

Para conciliar decisões de momentos diferentes, o NiceCar é descrito em três camadas:

1. **Demonstração atual:** protótipo/modelo básico usado para visualizar uma parte do funcionamento. O estado real do demo precisa ser revalidado no workspace antes de reaproveitar qualquer código.
2. **MVP operacional especificado:** gestão de oficinas de estética automotiva, com autenticação/RBAC, clientes PF/PJ e veículos, catálogo, OS, checklists, extras aprovados, portal, estoque, financeiro básico, auditoria e aparência/white-label demonstrativo. No contexto local, gateway e NF são mocks. O roteiro de demo não equivale ao sistema pronto.
3. **Sistema completo pretendido:** ecossistema com consumidor, prestador completo, prestador independente de serviço rápido e administração NiceCar; marketplace, conta do consumidor, histórico veicular compartilhado com autorização, assinaturas, pagamentos e repasses.
4. **Expansão por segmentos:** Lavacar, Estética, Martelinho, Autoelétrica, Mecânica nacional, Mecânica importados, Mecânica de elétricos, Borracharia, Performance e Mecânica de luxo. São frentes de produto a construir por etapas; não são sistemas já entregues.

O plano completo não reduz o objetivo final; ordena a construção para que a demonstração inicial evolua sem comprometer segurança, dados ou operação.

## Estado das decisões

- **Regras do MVP de estética:** ia/contexto/02-regras-negocio.md, IDs RN-xx; estados: 03-estados-os.md, IDs ST-xx; permissões: 04-rbac.md; decisões arquiteturais: 08-decisoes.md, ADR-xx.
- **Visão e expansão:** documentos 01, 02, 03 e o pacote Antigravity deste diretório.
- **Conflitos/pendências:** framework Python, hospedagem/uso de runtime do Next.js, pagamentos marketplace, entidade consumidor global, fronteira dos dados entre oficinas, adesão dos dez módulos e condições comerciais precisam de decisão explícita.
- **Implementação:** somente evidência de código e validação permite marcar uma capacidade como pronta.

## Vocabulário de estado

- **Confirmado no contexto:** requisito escrito; ainda requer código e teste para ser considerado entregue.
- **Planejado:** incluído em roadmap ou backlog.
- **Proposta:** recomendação aguardando validação.
- **Não evidenciado:** não encontrado no código acessível na auditoria.
- **Implementado e validado:** código presente e critério de aceite comprovado.

## Fonte, escopo e precedência

1. Evidência no código/ambiente prova estado de implementação.
2. Regras RN/ST/ADR no contexto local descrevem regras já decididas para o MVP de estética.
3. Visão de produto e decisões aprovadas em conversa definem sistema completo; itens comerciais/procedurais ainda em aberto permanecem identificados como tal.
4. O pacote Antigravity governa ordem de execução e qualidade; não altera regras de negócio sem registrar decisão.
