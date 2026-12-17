# Escopo e critérios do protótipo

## Objetivo

Validar linguagem, hierarquia, identidade visual e compreensão dos fluxos principais antes de iniciar implementação. O protótipo demonstra os pontos de contato conectados, não um sistema integrado ou serviço disponível.

## Primeira versão do Figma

1. Página de marca/tokens com assinatura proposta e os três temas.
2. Site consumidor: página inicial, busca por categoria/região em lista + mapa, comparação de prestadores, perfil e reputação.
3. Site/app consumidor: cadastro e consentimento, garagem/veículo, endereço, contato/chat, pedido, orçamento, acompanhamento, aviso de pronto, aceite/recusa, avaliação e histórico.
4. Site comercial do prestador: core, módulos (placeholders até catálogo aprovado), preço como valor a validar e CTA de demonstração.
5. Painel prestador: agenda/tarefas, ordens de serviço, resumo de OS e financeiro básico.
6. App prestador: tarefa do dia, checklist/evidências e estado de sincronização.
7. Console CodeMatrix: ativar prestador/módulo com confirmação e auditoria.
8. Operação emergencial: fila de chamados, despacho e tratamento de indisponibilidade.

O board de consumidor atual no Figma ainda cobre apenas início/garagem e pedido emergencial. Busca no mapa, reputação, mensagens, pedido detalhado, orçamento, execução, serviço pronto e histórico estão especificados em `product/consumer-full-journey.md` e `product/consumer-journey-flow.mmd`; essas telas ficam para a próxima edição do arquivo Figma.

## Fora do escopo

Pagamento real, autenticação integrada, localização operacional, integração PSP, regras fiscais, contratos de produção, cálculo definitivo de preços, automação de despacho e decisões de controlador/operador LGPD.

## Validação com usuários

Convidar consumidores, proprietários/gestores e pessoas da equipe que representem baixa familiaridade digital. Testar tarefas com protótipo moderado e observar se a pessoa consegue concluir sem instrução. Critérios: preço/responsável compreendidos, pedido emergencial não confundido com confirmação, ordem e aprovação entendidas, acesso do prestador restrito ao negócio, pendências recuperáveis e dados protegidos compreensíveis.

## Métricas para estudo inicial

- Conclusão por tarefa sem ajuda.
- Erros de compreensão/reversão e tentativas repetidas.
- Tempo e número de passos, como sinal comparativo e não objetivo isolado.
- Confiança para identificar prestador, cobrança e estado de confirmação.
- Compreensão de permissões, compartilhamento de dados e próximos passos.
