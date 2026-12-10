# Nice Car — identidade visual e fluxos

**Versão:** 1.0  
**Data:** 10 de dezembro de 2026  
**Estado:** material de descoberta e prototipação; não representa interface implementada nem identidade final aprovada.

## Pacote de identidade

O pacote completo e editável está em [`deliverables/NiceCar_Visual_Identity/`](../deliverables/NiceCar_Visual_Identity/). Comece pelo [README do pacote](../deliverables/NiceCar_Visual_Identity/README.md), que descreve o estado, as superfícies, os ativos e as decisões abertas. O protótipo HTML é conceitual; as imagens são visuais fictícios.

O Figma de referência está em [Nice Car — Identidade Visual e Protótipo Inicial](https://www.figma.com/design/2010PpcddbwtgWAhqXJIk1). A página do produto contém fluxos e telas ainda sem todas as transições conectadas. Consulte `prototype/figma-link.md` e `prototype/prototype-scope.md` antes de tratar qualquer frame como especificação aprovada.

## Superfícies cobertas

1. Site público e aplicativo do consumidor.
2. Site comercial para aquisição de prestadores.
3. Painel web e aplicativo operacional do prestador.
4. Console administrativo CodeMatrix, isolado por função e autorização.
5. Operação de despacho emergencial Nice Car, separada da administração SaaS.

O backend e a plataforma de dados podem ser compartilhados; cada superfície deve apresentar seu público, escopo e responsabilidades com clareza. O painel CodeMatrix não administra o negócio do prestador e o prestador não acessa o console interno.

## Jornada completa do consumidor

O fluxo detalhado está em [`product/consumer-full-journey.md`](../deliverables/NiceCar_Visual_Identity/product/consumer-full-journey.md). O diagrama editável está em [`product/consumer-journey-flow.mmd`](../deliverables/NiceCar_Visual_Identity/product/consumer-journey-flow.mmd), com instruções em [`product/consumer-journey-flow-instructions.md`](../deliverables/NiceCar_Visual_Identity/product/consumer-journey-flow-instructions.md).

A jornada cobre descoberta no site, navegação como visitante ou criação de conta, verificação, cadastro de veículo e endereço, busca por categoria e região, mapa e lista, reputação, comparação de prestadores, contato por mensagem/chat, solicitação, orçamento, aceite ou recusa, acompanhamento, alerta de serviço pronto, aceite ou contestação da entrega, pagamento conforme o modelo contratado, avaliação e histórico. Inclui estados de erro, cancelamento, consentimento e recuperação, a validar com consumidores e prestadores antes do congelamento do escopo.

## Princípios para validar antes de implementar

- Usar linguagem simples, indicar claramente a próxima ação e permitir retomar tarefas interrompidas.
- Pedir somente os dados necessários para a etapa atual; explicar finalidade e compartilhamento antes de expor dados a prestadores.
- Mostrar origem, data e contexto das avaliações; evitar apresentar reputação como garantia de resultado.
- Tornar preços, orçamento, alterações de escopo, identidade do fornecedor e regras de cancelamento compreensíveis antes da confirmação.
- Dar retorno visível para envio, falha, recebimento e leitura de mensagens; oferecer canal alternativo quando chat ou notificações falharem.
- Não usar a costura vermelha como estado semântico; manter contraste, foco, alvos de toque e suporte a leitor de tela.
- Separar a contratação de SaaS do prestador da contratação de serviço emergencial prestado pela Nice Car.

## Critérios para considerar os fluxos prontos para especificação

- Consumidores com pouca familiaridade digital conseguem concluir as tarefas principais sem orientação do pesquisador.
- Os fluxos de sucesso, recusa, falha, cancelamento, indisponibilidade e suporte estão documentados por superfície.
- Dados compartilhados e consentimentos têm finalidade, escopo, duração, revogação e trilha de auditoria definidos.
- Cada tela informa quem presta, quem cobra e quem responde por orçamento, execução, garantia e suporte.
- A validação visual cobre celular, tablet e computador, incluindo acessibilidade e estados vazios/erro/carregamento.
- Decisões abertas permanecem identificadas; protótipo ou documento não é tratado como evidência de funcionalidade entregue.
