# Nice Car | Visão do produto e fluxos
Data de consolidação: 04/12/2026
Status: documento de planejamento; requisitos discutidos, não necessariamente implementados.

## 1. Visão
Nice Car é um ecossistema automotivo com marketplace e SaaS para conectar consumidores, oficinas/estabelecimentos, pequenos prestadores independentes e a administração da plataforma. O veículo é o eixo do sistema: seu histórico deve acompanhar o veículo ao longo do tempo, mesmo quando diferentes prestadores executam serviços.

## 2. Quatro experiências integradas

### 2.1 Consumidor final (B2C)
- Conta gratuita para pessoa física; cadastro e gestão de um ou vários veículos.
- Dados técnicos, fotos, documentos, edição, arquivamento e transferência de veículo.
- Solicitar serviços por categoria ou descrição livre; IA pode interpretar a solicitação e pedir esclarecimentos.
- Descobrir prestadores por especialidade, localização, disponibilidade e reputação.
- Ver perfil, fotos, fachada, distância e serviços oferecidos.
- Conversar, pedir e comparar orçamentos, agendar, reagendar e cancelar.
- Acompanhar atendimento, aprovações, execução e histórico do veículo.
- Avaliar prestadores e publicar recomendações.
- Pessoa jurídica consumidora e gestão de frotas ficam previstas para fase futura.

### 2.2 Prestador completo (B2B SaaS)
- Oficinas e estabelecimentos contratam plano base de gestão e módulos adicionais.
- Cadastro empresarial, unidades, página pública, identidade visual, fotos, serviços e especialidades.
- Agenda, recepção, diagnóstico, orçamento, ordens de serviço, funcionários e permissões.
- Atendimento originado pela plataforma ou presencialmente.
- Pré-cadastro de veículo na recepção quando o consumidor ainda não possui conta ou veículo cadastrado.
- Registro fotográfico na entrada, reclamações, condições e observações.
- Relatórios gerenciais de serviços, produtividade, caixa informado, custos e resultado estimado. Não substituir contabilidade oficial.

### 2.3 Pequenos prestadores e serviços rápidos
- Experiência operacional separada e simplificada, preferencialmente pelo aplicativo.
- Casos: guincho, socorro mecânico/elétrico, bateria, borracharia móvel, chaveiro, mecânico móvel e pequenos reparos.
- Atendimento em via pública, residência, estabelecimento, por região ou agendado.
- Busca, localização, disponibilidade, solicitação, aceite, acompanhamento, conclusão e avaliação.
- Cobrança do consumidor pelo aplicativo/site Nice Car e repasse posterior ao prestador, conforme regras do PSP e do contrato.
- Não obrigar esse profissional a utilizar a gestão completa de uma oficina.
- Cadastro, ativação, suspensão e administração desses prestadores pelo painel de proprietário Nice Car.

### 2.4 Administração Nice Car
Painel interno para gerir consumidores, prestadores completos e independentes, empresas, unidades, contratos, assinaturas, módulos, preços, pagamentos, repasses, campanhas, parcerias, conteúdo, moderação, suporte, segurança, métricas e receita.

## 3. Fluxo do consumidor
1. Cadastro e autenticação.
2. Cadastro/seleção do veículo.
3. Descrição do problema ou serviço desejado.
4. Triagem e perguntas de esclarecimento, com IA como apoio e sem diagnóstico definitivo.
5. Busca e recomendação de prestadores compatíveis.
6. Contato, orçamento e/ou contratação imediata de serviço rápido.
7. Agendamento ou despacho emergencial.
8. Aprovações necessárias.
9. Execução e registro de serviços, peças e valores.
10. Pagamento conforme modalidade: diretamente ao estabelecimento completo no escopo inicial; pelo app para serviços rápidos.
11. Atualização do histórico do veículo e avaliação.

## 4. Fluxo do prestador completo
1. Cadastro empresarial, unidades, módulos e serviços.
2. Configuração de perfil, página pública, fotos e identidade visual.
3. Gestão de agenda e disponibilidade.
4. Recepção e identificação do veículo.
5. Registro de fotos, estado de entrada e reclamações.
6. Diagnóstico e orçamento.
7. Aprovação do custo de diagnóstico/desmontagem, quando aplicável.
8. Aprovação separada do orçamento de reparo.
9. Execução, registro de peças, serviços e atividades.
10. Autorização explícita para serviços extras.
11. Registro do pagamento feito diretamente ao estabelecimento.
12. Encerramento, histórico e avaliações.

### Aprovações distintas
- Diagnóstico/desmontagem: informar previamente o custo do procedimento e obter autorização antes de iniciar. Se autorizado e executado, o serviço de diagnóstico pode ser devido mesmo que o reparo não seja contratado.
- Reparo: orçamento separado; se recusado, o veículo pode ser retirado após quitação dos custos previamente autorizados.
- Extras: qualquer serviço ou custo adicional exige nova autorização rastreável.

## 5. Avaliações
- Avaliação pública do prestador pelo consumidor, quando o consumidor optar por publicar recomendação.
- Avaliações privadas de consumidores feitas por prestadores e avaliações privadas de prestadores feitas por consumidores, com visibilidade restrita ao grupo correspondente.
- O avaliado não vê sua nota privada recebida; regras de acesso, contestação, retenção e moderação precisam ser definidas com cuidado jurídico e de privacidade.

## 6. Exceções que precisam de tratamento
Múltiplos veículos; veículo de terceiro com autorização; cadastro incompleto; ausência de prestador; incompatibilidade técnica; agenda indisponível; cancelamento; no-show; diagnóstico divergente; falta de peças; atraso; aprovação parcial, recusa ou expiração; serviço adicional; garantia; reclamação; correção auditável do histórico.

## 7. Princípios
- O consumidor controla sua identidade e seus veículos.
- O prestador não é proprietário do histórico automotivo.
- O histórico é compartilhado apenas com autorização e regras de acesso.
- Solicitação, agendamento, atendimento emergencial e ordem de serviço são conceitos distintos.
- IA auxilia triagem e recomendação, não substitui diagnóstico técnico nem decisões de segurança.
