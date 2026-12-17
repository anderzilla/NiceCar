# Componentes e padrões de interface

## Navegação

- Site público: marca, navegação curta, localização/serviço quando relevante, ação primária e acesso à conta.
- App consumidor: início, buscar, garagem e perfil; socorro acessível sem procurar em menus profundos.
- Painel prestador: visão geral, ordens, agenda, clientes, estoque, financeiro e equipe conforme permissões/módulos.
- App prestador: hoje, tarefas, atendimento, notificações e perfil; operações longas ficam no painel web.
- Console CodeMatrix: separação visual e de sessão do painel prestador, com escopo/tenant sempre visível.

## Componentes essenciais

### Botões

Um botão principal por contexto, com verbo explícito. Estados: padrão, foco, pressionado, desabilitado, carregando. Ações irreversíveis devem pedir revisão clara da consequência. Alvos de toque móveis recomendados de pelo menos 44×44 px.

### Cartões de atendimento

Mostrar serviço, prestador/responsável, veículo, data, preço ou estado da estimativa, status textual e próxima ação. Nunca resumir a informação crítica apenas por cor.

### Estado de OS

Rascunho → aguardando aprovação → aprovado → em execução → aguardando cliente/peça → concluído → cancelado, com trilha de eventos e ator. Estados finais/alternativos dependem de regra comercial e devem ser configuráveis.

### Consentimento e dados globais

Separar aviso de tratamento necessário à solicitação dos compartilhamentos opcionais. Informar quem acessa cada dado e finalidade. Permitir revisão e revogação sem prometer apagar registros que precisem ser retidos por obrigação legal; política e base legal requerem validação especializada.

### Financeiro

Separar previsto, autorizado, capturado/pago, liquidado, estornado e conciliado. Exibir bruto, taxas, devoluções e líquido. Distinguir cobrança CodeMatrix SaaS, recebimento do prestador e cobrança de emergência Nice Car.

### Mensagens e alertas

Usar título curto, explicação, ação para resolver, responsável e prazo quando aplicável. Ajuda humana disponível em emergência, cobrança, acesso bloqueado e incidente.

## Conteúdo mínimo por tela

1. Título orientado à tarefa.
2. Uma frase que explique o contexto.
3. Conteúdo necessário com hierarquia clara.
4. Uma ação principal e alternativa secundária compreensível.
5. Estado de carregamento, vazio, erro e sucesso quando fizer sentido.
