# Nice Car | Arquitetura, módulos e modelo comercial
Data: 04/12/2026
Status: diretrizes propostas para validação técnica, financeira e jurídica.

## 1. Estratégia arquitetural
Não construir dez sistemas independentes nem um produto isolado para cada tipo de prestador. Construir um núcleo compartilhado e experiências específicas por perfil.

Núcleo comum:
- Identidade, autenticação, autorização e gestão de sessões.
- Multi-tenant: empresa, estabelecimento, unidade, usuário e funcionário.
- Cadastro universal de veículos e histórico automotivo.
- Catálogo de categorias e serviços.
- Geolocalização, áreas de atendimento, busca e descoberta.
- Solicitações, agendamentos, atendimentos emergenciais e ordens de serviço separados.
- Comunicação, notificações, arquivos e evidências.
- Consentimentos, auditoria, logs e trilha de alterações.
- Avaliações, reputação e moderação.
- Cobrança, faturamento, conciliação e repasses conforme o tipo de prestador.

## 2. Módulos contratáveis do prestador completo
| Código sugerido | Módulo |
|---|---|
| CAR_WASH | Lavacar |
| AUTO_DETAILING | Estética automotiva |
| PAINTLESS_DENT | Martelinho de ouro |
| AUTO_ELECTRICAL | Autoelétrica |
| DOMESTIC_MECHANICS | Mecânica nacional |
| IMPORTED_MECHANICS | Mecânica de importados |
| EV_MECHANICS | Mecânica de elétricos |
| TIRE_SHOP | Borracharia |
| PERFORMANCE | Performance |
| LUXURY_MECHANICS | Mecânica de luxo |

Cada módulo deve habilitar catálogo, formulários, regras, permissões, telas, relatórios e capacidades específicas, sem duplicar identidade, veículos, clientes ou ordens de serviço.

## 3. Pequenos prestadores
- Aplicativo com jornada simplificada, orientada a disponibilidade, despacho e execução em campo.
- Perfil e cadastro administráveis no painel do proprietário Nice Car.
- Tipos de serviço, raio/região, horários, capacidade, documentação e status de verificação.
- Estados operacionais explícitos: disponível, ocupado, pausado, offline, suspenso.
- Fluxo de solicitação, aceite/recusa, localização e acompanhamento, chegada, execução, conclusão e contestação.
- Suporte a preço fixo, estimativa, orçamento adicional ou tarifa dinâmica somente após regras transparentes e aprovação do cliente.

## 4. Administração do proprietário
O painel Nice Car deve administrar:
- Consumidores, prestadores completos, prestadores independentes e funcionários.
- Verificação de identidade/empresa, documentos e situação cadastral.
- Categorias, módulos, catálogo, regiões e disponibilidade.
- Planos, contratos, módulos contratados, vigência, cobrança e inadimplência.
- Taxas da plataforma, transações, estornos, chargebacks, repasses e conciliação.
- Moderação, reclamações, disputas, bloqueios e trilha de auditoria.
- Campanhas, conteúdo, parcerias e futuro clube de fidelidade.
- Métricas operacionais, financeiras e de qualidade.

## 5. Modelo comercial discutido
- Consumidor pessoa física: gratuito no modelo inicial.
- Prestador completo: assinatura mensal com plano base e módulos adicionais.
- Permanência mínima proposta de 12 meses para contrato base.
- Módulos: adição/remoção com efeito na fatura seguinte e permanência mínima de um mês por módulo.
- Foi discutido um ajuste gratuito por módulo durante o contrato anual; alterações adicionais poderiam ter taxa equivalente a uma mensalidade do módulo. Regra ainda não validada.
- Personalização profissional da página do prestador foi estimada inicialmente em R$ 1.500 ou mais; preço preliminar, sujeito a escopo e aprovação.
- Pequenos prestadores: modelo de cobrança transacional e repasse a definir.
- Futuro clube de fidelidade pago pelo consumidor, com benefícios e preços especiais configurados pelos prestadores.
- Parcerias futuras com postos, fornecedores, consumíveis, sorteios e benefícios.

## 6. White label
Modelos prontos e personalização de cores, fotos, estilo e layout. O prestador pode configurar sozinho ou contratar serviço profissional. Definir limites de personalização, revisão, publicação, suporte e propriedade dos materiais.

## 7. Separação financeira essencial
- Oficinas/estabelecimentos completos: no escopo inicial, pagamento do serviço diretamente ao estabelecimento; a plataforma registra a informação, sem processar esse pagamento.
- Pequenos prestadores de resposta rápida: pagamento pelo app Nice Car, com a plataforma intermediando a cobrança e realizando o repasse por provedor de pagamentos adequado.
- Não misturar receita de assinatura SaaS, comissão transacional, valores devidos ao prestador, taxas do PSP, estornos e reservas.

## 8. Modelo de dados conceitual
Entidades a validar no desenho físico:
User, ConsumerProfile, Provider, ProviderLocation, ProviderWorker, Tenant, Subscription, Contract, Module, ProviderModule, ServiceCategory, Service, Vehicle, VehicleAccessGrant, VehicleHistoryEntry, ServiceRequest, Quote, QuoteItem, Appointment, EmergencyJob, Dispatch, WorkOrder, WorkOrderApproval, WorkOrderItem, MediaAsset, Conversation, Message, Review, PaymentIntent, Payment, Refund, Chargeback, Payout, LedgerEntry, FeeRule, ConsentRecord, AuditLog, Notification.

Não é um schema definitivo. IDs, cardinalidades, estados, índices, retenção, isolamento tenant e regras de acesso precisam ser definidos antes das migrations.

## 9. Requisitos não funcionais
Segurança por padrão, isolamento multi-tenant, criptografia em trânsito e repouso quando aplicável, segregação de funções, backups testados, observabilidade, disponibilidade, recuperação de desastre, acessibilidade, desempenho, trilhas de auditoria e conformidade LGPD.
