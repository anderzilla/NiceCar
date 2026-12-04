# Pacote de execução do NiceCar no Antigravity

Este pacote orienta o Antigravity a evoluir a demonstração inicial para o sistema completo. Ele é um plano de engenharia e um conjunto de prompts; não é código de produto.

## Arquitetura de referência

Antes de implementar, leia o [blueprint completo](../arquitetura/README.md) e confirme/registre as ADRs técnicas. O demo serve como referência de comportamento; o produto será criado em uma base limpa, sem copiar cegamente a estrutura do protótipo.

## Arquivos

- [Prompt mestre](PROMPT-MESTRE.md): instruções permanentes para a sessão de implementação.
- [AG-00 — Revalidar demo e baseline](00-REVALIDAR-DEMO.md): primeira tarefa, somente leitura.
- [Fases e gates](01-FASES-E-DEPENDENCIAS.md): ordem sugerida, dependências e critérios de saída.
- [Backlog por épicos](02-BACKLOG-POR-EPICOS.md): objetivos e aceite das entregas de código.
- [Modelo de tarefa](03-MODELO-DE-TAREFA.md): formato para criar tarefas pequenas executáveis.
- [Decisões pendentes](04-DECISOES-PENDENTES.md): decisões de produto/comercial que não devem ser inventadas pelo agente.
- [Checklist de aceite](05-CHECKLIST-DE-ACEITE.md): definição comum de pronto.

## Como iniciar

1. Abra no Antigravity a raiz local `G:\NiceCar` (ou a raiz equivalente deste workspace).
2. Confirme que `codigo/` é o clone de `anderzilla/NiceCar`; não substitua nem apague a demonstração durante a verificação.
3. Cole o [Prompt mestre](PROMPT-MESTRE.md) nas instruções da tarefa/sessão.
4. Execute primeiro o prompt de [AG-00](00-REVALIDAR-DEMO.md). Essa etapa não altera código; ela confirma qual demo existe, em qual branch e como ela se relaciona ao repositório.
5. Após validar o baseline, escolha os próximos épicos desimpedidos em [fases](01-FASES-E-DEPENDENCIAS.md) e [backlog](02-BACKLOG-POR-EPICOS.md). Faça uma tarefa vertical por vez.
6. Atualize o estado, evidências, decisões e links de arquivos ao final de cada tarefa.

## Regra de preservação

O histórico desta auditoria encontrou apenas um esqueleto na branch GitHub consultada. Anderson esclareceu que houve uma demonstração básica. Portanto, AG-00 deve localizar a demonstração correta no workspace e registrar sua evidência antes de o agente criar, mover ou substituir qualquer arquivo. Se o demo estiver em outra pasta/branch, ou houver mudança local não commitada, o agente deve trabalhar preservando-a e explicitar o caminho/base usados.

## Regras de escopo

- O objetivo final é o sistema NiceCar completo descrito em `docs/`; a demonstração é referência funcional.
- O MVP de estética continua como primeira fatia operacional conforme o contexto `ia/contexto/09-escopo-demo.md`.
- Marketplace, gestão SaaS, os dez segmentos e operações financeiras reais entram em fases próprias.
- Nenhuma taxa, prazo contratual, regra fiscal ou política jurídica em aberto pode ser criada por suposição.
- O agente pode criar código e testes conforme as tarefas; não deve publicar, implantar em produção, processar pagamentos reais nem apagar o demo.
