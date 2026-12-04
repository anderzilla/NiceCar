# Pacote de execução do NiceCar no Antigravity

Este pacote orienta o Antigravity a evoluir a demonstração inicial para o sistema completo. Ele é um plano de engenharia e um conjunto de prompts; não é código de produto.

## Arquitetura de referência

Leia o [blueprint](../arquitetura/README.md), as [instruções dos agentes](../agents/README.md) e os [princípios de UX](../agents/UX-PRINCIPIOS.md). Backend Python central; web Next.js/React; mobile React Native. FastAPI é candidato sujeito a ADR. O demo serve como referência de comportamento; o produto será criado em uma base limpa, sem copiar cegamente a estrutura do protótipo.

## Arquivos

- [Prompt mestre](PROMPT-MESTRE.md): instruções permanentes para a sessão de implementação.
- [Agentes especializados](../agents/PROMPTS-POR-PAPEL.md): papéis e instruções reutilizáveis para produto, backend, web, mobile, UX, QA, segurança e operação.
- [Princípios de UX](../agents/UX-PRINCIPIOS.md): simplicidade para clientes e prestadores automotivos.
- [AG-00 — Revalidar demo e baseline](00-REVALIDAR-DEMO.md): primeira tarefa, somente leitura.
- [Fases e gates](01-FASES-E-DEPENDENCIAS.md): ordem sugerida, dependências e critérios de saída.
- [Backlog por épicos](02-BACKLOG-POR-EPICOS.md): objetivos e aceite das entregas de código.
- [Modelo de tarefa](03-MODELO-DE-TAREFA.md): formato para criar tarefas pequenas executáveis.
- [Decisões pendentes](04-DECISOES-PENDENTES.md): decisões de produto/comercial que não devem ser inventadas pelo agente.
- [Checklist de aceite](05-CHECKLIST-DE-ACEITE.md): definição comum de pronto.

## Como iniciar

1. Abra no Antigravity a raiz local G:\NiceCar (ou a raiz equivalente deste workspace).
2. Confirme que codigo/ é o clone de anderzilla/NiceCar; não substitua nem apague a demonstração durante a verificação.
3. Cole o [Prompt mestre](PROMPT-MESTRE.md) nas instruções da tarefa/sessão.
4. Execute primeiro o prompt de AG-00. Essa etapa não altera código; ela confirma qual demo existe, em qual branch e como ela se relaciona ao repositório.
5. Depois de AG-00, valide ADRs e decida explicitamente a hospedagem Next.js: runtime Node para recursos de servidor ou exportação estática com limitações. Isso trata apenas da camada web; o backend de negócio continua Python.
6. Após validar o baseline, escolha os próximos épicos desimpedidos em fases e backlog. Faça uma tarefa vertical por vez.
7. Atualize estado, evidências, decisões e links ao final de cada tarefa.

## Regra de preservação

A auditoria GitHub encontrou um scaffold. Anderson confirmou que existe uma demonstração básica. Portanto, AG-00 deve localizar a demonstração correta no workspace e registrar evidência antes de criar, mover ou substituir arquivos. Se o demo estiver em outra pasta/branch, ou houver mudança local não commitada, preservar e explicitar caminho/base usados.

## Regras de escopo

- O objetivo final é o sistema NiceCar completo descrito em docs/; a demonstração é referência funcional.
- O MVP de estética é a primeira fatia operacional, não o objetivo final reduzido.
- Marketplace, gestão SaaS, os dez segmentos e operações financeiras reais entram em fases próprias.
- Nenhuma taxa, prazo contratual, regra fiscal ou política jurídica em aberto pode ser criada por suposição.
- O agente pode criar código e testes conforme tarefas; não deve publicar, implantar em produção, processar pagamentos reais nem apagar o demo.
