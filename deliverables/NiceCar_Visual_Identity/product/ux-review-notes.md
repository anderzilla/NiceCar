# Síntese das revisões estratégicas e de UX

O pacote foi revisado por três frentes: fluxos e usabilidade, estratégia/limites operacionais e sistema visual/acessibilidade. As recomendações abaixo foram incorporadas aos fluxos, aos critérios de aceite e às telas do Figma.

## Decisões de experiência aplicadas

- Separar consumidor, prestador, CodeMatrix e operação Nice Car Emergencial por objetivos, superfícies e permissões.
- Manter a gestão completa no painel web do prestador e uma experiência móvel de execução no app.
- Reduzir esforço por etapa com ações principais claras, linguagem simples, progresso, preservação de dados e recuperação de falhas.
- Explicar preço e responsável antes de contratar; não apresentar emergência como confirmada antes do aceite operacional.
- Usar acesso mínimo, finalidade e registro para dados globais de consumidor/veículo e suporte administrativo.
- Tornar preço, compartilhamento, autorização, estoque e financeiro conceitos legíveis; evitar status dependente apenas de cor.
- Incluir estados vazios, falhas de GPS/conectividade, indisponibilidade, cancelamento, erro de pagamento, permissão insuficiente e ajuda humana.

## Funcionalidades críticas que protegem a simplicidade

- Central de pendências por perfil, com atalho para a tarefa seguinte.
- Trilha de auditoria para mudança de módulo, contrato, permissão, valor, estado e incidentes.
- Rascunho recuperável e estado explícito de sincronização offline.
- Resumo de orçamento/aprovação e histórico compartilhável com o consumidor.
- Painel de financeiro com bruto, taxa, estorno, líquido, pagamento e liquidação separados.
- Alternativa de endereço manual e canal humano no pedido emergencial.
- Perfis iniciais para equipe, com explicação em linguagem do cotidiano e ajuste pelo administrador.

## Riscos que devem permanecer visíveis

O protótipo não resolve se a Nice Car Emergencial é fornecedora ou intermediadora, quem fatura e recebe, quem responde por incidentes, qual PSP será usado, quais papéis LGPD se aplicam, nem o protocolo para veículos elétricos. Esses pontos aparecem em `open-decisions.md` e não devem ser codificados como políticas definitivas em conteúdo/telas.

## Teste com usuários

Validar em tarefas sem treinamento prévio, observando onde a pessoa hesita, interpreta errado ou abandona. Não explicar a interface durante a tarefa. Depois, perguntar quem presta, quem cobra, quando houve confirmação, quais dados são compartilhados e como pedir ajuda. Rever textos e telas com as falhas reais observadas.
