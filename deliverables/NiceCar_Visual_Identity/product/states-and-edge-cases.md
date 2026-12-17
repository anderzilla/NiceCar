# Estados, exceções e critérios de aceite UX

## Estados transversais

| Estado | O que a interface explica | Recuperação esperada |
|---|---|---|
| Carregando | O que está sendo buscado | Evitar toque repetido; permitir cancelar quando seguro |
| Vazio | Por que não há itens e o que fazer | Ação útil como criar, limpar filtro ou ampliar busca |
| Erro recuperável | O que falhou sem código incompreensível | Preservar preenchimento e tentar novamente |
| Sem conexão | O que está salvo localmente e não foi sincronizado | Retomar envio sem duplicar cobrança/OS |
| Permissão negada | Por que a permissão é necessária | Alternativa manual sempre que viável |
| Acesso insuficiente | Qual perfil está ativo e quem pode conceder acesso | Contatar administrador da empresa |
| Ação concluída | Resultado e próximo passo | Comprovante/resumo quando aplicável |
| Indisponibilidade | Serviço ainda não confirmado | Alternativa, reagendamento ou ajuda humana |
| Pendência | Responsável, motivo e prazo | Link direto para resolver |

## Critérios de aceite para teste moderado

- A pessoa identifica sem ajuda quem presta o serviço, quem cobra e em que momento o pedido é confirmado.
- O consumidor consegue pedir ou recusar um orçamento e localizar o registro dessa decisão.
- A pessoa consegue cadastrar veículo manualmente após falha de consulta por placa.
- O consumidor entende que dados globais não liberam o histórico de atendimento a todos os prestadores.
- O prestador consegue criar OS, aprovar orçamento, registrar material, concluir e entregar resumo sem instrução verbal.
- O colaborador entende por que uma ação foi bloqueada por permissão e a quem recorrer.
- A pessoa distingue valores previstos, aprovados, pagos e líquidos e não confunde caixa do prestador com cobrança SaaS/emergencial.
- Em falha de GPS/conexão ou falta de parceiro, a pessoa não entende que o socorro foi garantido.
- O uso de textura e costura não prejudica contraste, foco ou leitura; estado também tem rótulo e ícone.

## Caminhos críticos a validar

Cadastro/consentimento; garagem e compartilhamento; busca e orçamento; pedido emergencial; OS ponta a ponta; onboarding do prestador; caixa/contas; convidar equipe; ativar módulo; suporte a incidente.
