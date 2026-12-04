# Princípios de UX e interface do NiceCar

**Públicos principais:** consumidores finais, donos de oficinas, mecânicos, prestadores automotivos independentes e funcionários. O produto precisa funcionar bem para pessoas com diferentes níveis de familiaridade digital, inclusive durante o trabalho prático.

## Objetivo de experiência

A pessoa deve perceber com facilidade: onde está, o que precisa fazer agora, o que acontecerá ao tocar e se a ação foi concluída. A interface deve transmitir confiança e identidade automotiva sem parecer carregada ou técnica.

## Regras de desenho

1. **Uma tarefa principal por tela.** Destaque a ação mais importante e deixe ações secundárias em segundo plano.
2. **Fluxos guiados e curtos.** Divida cadastro, configuração e ordens de serviço em passos nomeados; mostre progresso e permita retomar rascunhos.
3. **Mostrar aos poucos.** Revele opções avançadas quando forem necessárias; não despeje todos os campos, métricas ou configurações de uma vez.
4. **Falar como o usuário.** Use português brasileiro comum. Explique termos inevitáveis junto ao campo; evite siglas e linguagem interna.
5. **Ajudar a evitar erro.** Bons padrões, exemplos, máscaras, validação no campo, confirmação para ações irreversíveis e possibilidade de revisar antes de enviar.
6. **Erros com saída.** Diga o que ocorreu em linguagem simples, o que a pessoa pode fazer agora e se os dados foram salvos. Não exponha código ou stack trace.
7. **Resposta clara à ação.** Indique salvamento, envio, aprovação, falha e processamento; não deixe a pessoa tocar várias vezes sem saber o estado.
8. **Design para o ambiente real.** Alvos de toque amplos, texto legível, contraste, baixo número de ações simultâneas e suporte a celular. Não dependa só de cor, hover ou gesto escondido.
9. **Automotivo com equilíbrio.** Paleta, fotografia, ícones e microdetalhes podem remeter ao setor; mantenha fundo e estrutura limpos e priorize informação operacional.
10. **Confiança em dinheiro e serviços.** Mostre valor total, itens, descontos e próximos passos; peça confirmação compreensível para cobrança, orçamento e cancelamento.
11. **Não exigir memorização.** Mostre contexto do veículo/cliente, resumo da ordem, filtros ativos e próximos passos pertinentes.
12. **Privacidade visível.** Explique quem verá informações compartilhadas, especialmente histórico de veículo e contato entre oficina e consumidor.

## Como avaliar uma jornada

Antes de considerar uma jornada pronta, responda:

- Uma pessoa que nunca usou o sistema consegue iniciar sem treinamento?
- Consegue concluir a tarefa principal sem ajuda e entender o resultado?
- Os rótulos e a ordem correspondem ao trabalho real de uma oficina/prestador?
- Há como corrigir um erro sem perder todo o preenchimento?
- Em celular, com tela menor e conexão ruim, o fluxo continua compreensível?
- Uma ação importante pode ser confundida com outra ou interpretada como concluída antes da hora?
- O conteúdo evita constranger ou infantilizar usuários com pouca experiência digital?

## Validação

Em fluxos de alto impacto, valide protótipos com representantes de cada público antes de codificar. Registre cenário, perfil (sem dados pessoais), tarefa, conclusão, erros, dúvidas e alterações aplicadas. Se não houver participantes disponíveis, declare isso como limitação; revisão do agente não substitui pesquisa com usuários.
