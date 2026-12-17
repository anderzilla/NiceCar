# Nice Car — checklist de produção e prontidão para futura independência

**Versão:** 1.0  
**Data:** 7 de dezembro de 2026  
**Estado:** checklist de planejamento; a seção de independência futura não autoriza constituir ou separar uma empresa agora  
**Relacionado:** [Plano estratégico de execução](12-PLANO-ESTRATEGICO-EXECUCAO-NICECAR.md)

## Como usar

- Marque um item somente quando houver evidência verificável: configuração, registro, contrato, execução, recibo, log ou aprovação identificável.
- Cada item precisa de responsável, data, evidência/link, resultado e eventual pendência. “Configurado” sem prova de teste não conta como aceite.
- **Produção controlada** é ambiente real com acessos e integrações de produção, mas escopo, participantes e volume limitados. O live test não substitui o aceite jurídico, fiscal, segurança ou operacional.
- Não use dados de cartão, documentos ou localização de pessoas alheias ao grupo autorizado. Use contas de teste próprias e dados mínimos.
- A prontidão para uma empresa separada é um **dossiê de preparação futura**. Nesta etapa, manter a operação sob a estrutura atual e documentar dependências e titularidades.

## A. Checklist de live test em produção antes do lançamento oficial

### A1. Autorização e escopo do teste

- [ ] Nomear responsável de lançamento e substituto com poder de pausar o teste.
- [ ] Definir objetivo, data/janela, região, categorias, usuários convidados, número máximo de pedidos e limites financeiros.
- [ ] Registrar quais caminhos serão testados: SaaS, emergência Plano 2, pagamentos, notificações, uploads, suporte e cancelamento.
- [ ] Definir o que será real, simulado ou desativado. Identificar explicitamente ações irreversíveis ou com efeito externo.
- [ ] Aprovar critérios de início, sucesso, pausa e retorno para cada fluxo.
- [ ] Confirmar que termos, aviso de privacidade e comunicação identificam o teste fechado, limites de cobertura e suporte disponíveis.
- [ ] Confirmar aprovações jurídicas, fiscais, de privacidade, seguro, parceiros e PSP exigidas para cada operação real incluída.
- [ ] Informar participantes sobre coleta de dados, cobrança real ou simulada, cancelamentos e canal de suporte.

### A2. Diferenças entre desenvolvimento, homologação e produção

- [ ] Manter um inventário por ambiente: contas cloud/projetos, região, domínios, banco, storage, segredos, identidade, PSP, e-mail/SMS/push, observabilidade, backups e responsáveis.
- [ ] Registrar para cada variável/configuração o valor esperado por ambiente, a origem do segredo e quem pode alterá-la. Nunca copiar credenciais de produção para desenvolvimento.
- [ ] Comparar versões de runtime, flags, migrações, políticas de rede, CORS, cookies, URLs de callback, limites, cron/jobs, certificados e políticas de retenção.
- [ ] Confirmar que produção não aponta para API, banco, bucket, fila ou conta PSP de desenvolvimento/homologação, e vice-versa.
- [ ] Usar contas, chaves e webhooks de produção separados; confirmar assinatura, rotação, endpoint e proteção contra repetição dos webhooks.
- [ ] Confirmar que o app/site público, painel do prestador e console interno usam domínios, audiences, callbacks e cookies corretos para produção.
- [ ] Revisar DNS, TLS, renovação de certificados, redirecionamentos HTTPS, cabeçalhos de segurança e domínios alternativos.
- [ ] Confirmar rate limits, limites de upload, tamanho/tipo de arquivos, proteção contra abuso e configuração de WAF/rede, se aplicável.
- [ ] Confirmar feature flags: emergenciais, split de pagamento, categorias de risco e módulos não aprovados ficam desativados por padrão.
- [ ] Revisar a diferença de build e runtime de cada app; validar SSR e sessões onde usados e páginas estáticas onde apropriado.
- [ ] Confirmar que logs e alertas não registram senhas, tokens, dados de cartão, documentos completos ou dados pessoais desnecessários.

### A3. Identidade, contas e acesso de produção

- [ ] Criar contas nominativas; remover contas compartilhadas e acessos de pessoas que não participam do teste.
- [ ] Exigir MFA para cloud, repositório, identidade corporativa, PSP, DNS, e-mail, analytics e consoles administrativos.
- [ ] Confirmar acesso de emergência (“break glass”) guardado, limitado, alertado, testado e com procedimento de rotação após uso.
- [ ] Testar login, logout, recuperação, expiração de sessão, revogação, MFA, bloqueio e recuperação de conta.
- [ ] Validar audiência e autorização: consumidor não acessa prestador/console; prestador A não acessa tenant B; console CodeMatrix não usa sessão pública.
- [ ] Testar permissões no backend/API, não apenas menus da interface; revisar logs de auditoria das ações administrativas.
- [ ] Confirmar que suporte usa acesso temporário, justificado, aprovado, limitado e auditável quando precisar atuar em tenant.
- [ ] Verificar chaves de serviço, contas de automação, runners e deploys com privilégio mínimo e rotação conhecida.

### A4. Infraestrutura, dados e recuperação

- [ ] Confirmar capacidade e limites contratados para API, worker, banco, conexões, armazenamento, fila, egress e observabilidade.
- [ ] Verificar health checks, readiness, autoscaling/limites, reinício de processos e comportamento em indisponibilidade de dependências.
- [ ] Confirmar criptografia em trânsito e em repouso onde suportada, rede privada do banco, regras de firewall e acesso administrativo.
- [ ] Confirmar backups automáticos, retenção e acesso restrito; executar restauração em ambiente isolado e registrar tempo/resultado.
- [ ] Definir e testar RPO/RTO apropriados ao piloto; não presumir que backup sem restauração seja recuperação válida.
- [ ] Executar a migração de produção previamente em cópia/ambiente equivalente; confirmar backup antes de mudança e plano de reversão compatível.
- [ ] Confirmar que jobs são idempotentes, reprocessamento é controlado e mensagens/eventos não duplicam cobrança ou atendimento.
- [ ] Testar falhas de banco, PSP, storage, e-mail e geolocalização com mecanismos seguros, sem provocar indisponibilidade destrutiva em produção.
- [ ] Confirmar monitoramento de disponibilidade, erros, filas, latência, custo, autenticação anômala, conciliação e alertas com destinatários de plantão.
- [ ] Testar criação/leitura/download de arquivos com URLs temporárias, controle de autorização e expiração; conferir remoção conforme política.

### A5. Fluxos SaaS e isolamento

- [ ] Criar tenant de teste real e usuários de cada papel; validar cadastro, convite, ativação e encerramento.
- [ ] Criar cliente, veículo, estoque, ordem/atendimento, funcionário, permissão, conta a pagar/receber e relatório dentro do escopo disponibilizado.
- [ ] Validar ativação, troca, suspensão e downgrade de plano/módulo; confirmar que autorização é decidida pela API.
- [ ] Verificar que downgrade não apaga dados indevidamente e que exportação, retenção e cancelamento seguem política publicada.
- [ ] Executar testes negativos entre dois tenants para API, pesquisa, arquivos, relatórios, jobs, cache, notificações e suporte.
- [ ] Verificar datas, fuso horário, moeda, arredondamento, paginação, duplicidade e relatórios por período.
- [ ] Confirmar que painéis mostram apenas os dados da empresa e unidade permitidas.

### A6. Fluxo de consumidor e privacidade

- [ ] Criar conta de consumidor de teste, cadastrar veículo e executar exercício de consulta/correção/eliminação conforme aplicável.
- [ ] Confirmar que a busca de prestadores não divulga histórico privado nem endereço/localização do consumidor.
- [ ] Testar concessão, escopo, revogação e registro do compartilhamento com prestador.
- [ ] Confirmar que cada prestador só vê a informação mínima para seu atendimento, pelo tempo necessário.
- [ ] Validar consentimentos e avisos no ponto correto, inclusive uso de localização, notificações e compartilhamento entre prestadores.
- [ ] Ensaiar atendimento a titular e registrar identidade, prazo interno, responsável e resposta sem depender de acesso informal ao banco.
- [ ] Confirmar que telemetria, ferramentas de suporte e analytics respeitam minimização e retenção.

### A7. Pagamentos, documentos e reconciliação

- [ ] Confirmar que o cadastro PSP de produção pertence à entidade contratual apropriada e que a atividade/conta foi aprovada pelo PSP.
- [ ] Confirmar que sandbox e produção têm chaves, webhooks e ambientes separados, com segregação entre SaaS e emergência.
- [ ] Testar pagamento aprovado, recusado, pendente, expirado, duplicado e confirmado tardiamente, com idempotência e atualização correta do pedido.
- [ ] Se usar cobrança real, limitar valor, participantes e número de operações; deixar claro que haverá cobrança real e como será devolvida.
- [ ] Testar reembolso total/parcial, cancelamento, chargeback simulado quando disponível e falha/atraso do PSP.
- [ ] Conciliar pedido, transação PSP, taxa, reembolso, documento fiscal e lançamento interno por identificador e período.
- [ ] Confirmar que valores de prestadores de campo não são tratados como saldo do marketplace no Plano 2; pagamentos a parceiros seguem processo aprovado de contas a pagar.
- [ ] Confirmar processo de fechamento diário, divergência, aprovação de reembolso e segregação de quem aprova e quem concilia.
- [ ] Verificar emissão/registro fiscal em modo permitido pelo contador; não emitir documento de teste que produza obrigação real sem instrução profissional.

### A8. Operação emergencial e parceiros (Plano 2)

- [ ] Conferir que entidade responsável, serviço, preço, região, horário e condições aparecem antes de confirmar pedido.
- [ ] Confirmar disponibilidade real de parceiro antes de prometer atendimento; testar rejeição/indisponibilidade e alternativa ao consumidor.
- [ ] Confirmar cadastro, identidade, habilitação, contrato, contatos de emergência e seguro do parceiro usado no teste.
- [ ] Testar despacho, aceite, recusa, chegada, localização, conclusão, evidência, reclamação, não comparecimento e falha de comunicação.
- [ ] Confirmar que localização do parceiro/consumidor é acessível só aos papéis e janelas autorizados e que há informação ao usuário.
- [ ] Validar scripts de suporte, triagem de segurança, acionamento de emergência, cancelamento, reembolso e escalonamento.
- [ ] Confirmar horário de atendimento humano compatível com o que foi prometido e contatos de plantão testados.
- [ ] Garantir que atividades de alta tensão/veículos elétricos não estejam habilitadas sem aprovação técnica e operacional específica.
- [ ] Testar suspensão imediata de categoria, região, parceiro ou checkout.

### A9. Notificações, apps e experiência

- [ ] Enviar e-mail/SMS/push de produção somente a participantes que autorizaram ou esperam a comunicação; validar remetente, domínio e templates.
- [ ] Testar links de convite, redefinição de senha e deep links sem expor tokens em logs ou analytics.
- [ ] Validar lojas/test builds, versões móveis, permissões, notificações, localização, câmera/fotos e comportamento após atualização.
- [ ] Testar dispositivos/navegadores suportados, acessibilidade básica, estados vazios, mensagens de erro e conectividade móvel intermitente.
- [ ] Verificar que mensagens de suporte e recibos apresentam a entidade e o canal corretos para cada fluxo.

### A10. Segurança e limites do teste

- [ ] Revisar dependências, vulnerabilidades críticas/altas, configuração de headers, cookies, CORS, uploads e endpoints administrativos.
- [ ] Fazer revisão de segurança autorizada; não executar scanner intrusivo, carga, brute force ou teste destrutivo em produção sem janela e escopo aprovados.
- [ ] Confirmar procedimento de incidente, contatos, coleta de evidência, preservação de logs e comunicação interna/externa.
- [ ] Verificar configurações de retenção e expurgo sem executar exclusão irreversível em dados que não sejam próprios de teste.
- [ ] Definir limite de custo e alertas de orçamento para recursos de cloud e serviços por uso.

### A11. Pausa, reversão e aceite final

- [ ] Definir gatilhos de pausa: cobrança incorreta, acesso entre tenants, exposição de dados, ausência de parceiro, incidente de segurança, divergência financeira ou indisponibilidade acima do limite aprovado.
- [ ] Testar botão/procedimento de desligar checkout, criação de pedidos e integrações afetadas sem derrubar funções não relacionadas.
- [ ] Registrar plano de reversão para aplicação, configuração, migração, DNS e integração; identificar ações que não são reversíveis.
- [ ] Fazer reunião de go/no-go com Produto, Engenharia, Operações, Financeiro, Segurança/Privacidade e assessores conforme risco.
- [ ] Anexar evidências e registrar pendências aceitas, dono e prazo antes de autorizar qualquer teste adicional.
- [ ] Após teste, reconciliar dinheiro, fechar pedidos, remover contas/convites temporários, revogar credenciais temporárias e revisar acessos.
- [ ] Registrar decisão: aprovado para continuar teste fechado, corrigir e repetir, ou suspender.

## B. Checklist de prontidão para Nice Car operar separadamente da CodeMatrix no futuro

### B0. Princípio: preparar agora, constituir quando houver decisão

- [ ] Manter este inventário atualizado sem criar hoje outra pessoa jurídica, conta bancária ou obrigação fiscal, salvo decisão independente aprovada.
- [ ] Não tratar conta bancária separada como substituta de pessoa jurídica: titularidade, contratos, notas, contabilidade e responsabilidade devem refletir a entidade real.
- [ ] Nomear um patrocinador para manter documentação de ativos, contratos e custos que futuramente possam ser separados.
- [ ] Revisar o dossiê antes de qualquer spin-off, entrada de investidor, transferência de ativos ou mudança de controlador.

### B1. Modelo societário e decisão de separação

- [ ] Comparar alternativas com advogado e contador: operação como unidade de negócio da CodeMatrix; subsidiária controlada; sociedade independente com os mesmos sócios; cisão/transferência ou outra estrutura cabível.
- [ ] Definir motivo e critérios de separação: investimento, risco operacional, governança, marca, exigência de parceiro, regime fiscal ou estratégia de venda.
- [ ] Preparar desenho de participação, capital, direitos de voto, administração, poderes, distribuição de lucros e regras de saída/resolução de conflitos.
- [ ] Avaliar impactos de responsabilidade, garantias, endividamento, contratos existentes, sucessão, grupo econômico e operações entre partes relacionadas.
- [ ] Produzir análise de custos recorrentes: contabilidade, jurídico, folha, tributos, licenças, seguros, auditoria, tecnologia, banco e compliance.
- [ ] Aprovar formalmente a estrutura pelos sócios/órgãos competentes e registrar atas/decisões; não executar transferência antes de aprovações necessárias.

### B2. Constituição, cadastros e licenças

- [ ] Escolher denominação e nome empresarial; verificar viabilidade, endereço e atividades econômicas permitidas na localidade.
- [ ] Definir tipo societário, contrato social, capital, sócios, administradores, poderes e endereços com assessoria profissional.
- [ ] Registrar o ato constitutivo no órgão competente e realizar inscrição no CNPJ pelo fluxo aplicável da REDESIM.
- [ ] Informar quadro societário/beneficiário final e atualizar alterações nos prazos e formatos exigidos à época.
- [ ] Obter inscrições fiscais estaduais/municipais quando aplicáveis, habilitação para documentos fiscais e cadastros de prestador/serviço exigidos.
- [ ] Verificar alvarás, licenças municipais, zoneamento e exigências específicas das atividades e endereços; distinguir operação digital de atendimento presencial/de campo.
- [ ] Definir regime tributário com estudo comparativo e parametrizar obrigações federais, estaduais e municipais conforme atividades reais.
- [ ] Implantar calendário fiscal e obrigações acessórias; validar impactos vigentes de IBS/CBS e documentos fiscais antes de começar a faturar.
- [ ] Obter certificado digital e credenciais governamentais sob custódia corporativa, com responsáveis e recuperação controlada.

A abertura de pessoa jurídica no Brasil passa por consulta de viabilidade, registro e inscrições conforme órgão/localidade; confirmar o procedimento vigente no [serviço oficial de abertura pelo REDESIM](https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/cadastros/cnpj/solicitacao-de-atos-perante-o-cnpj-por-meio-da-internet/inscricao-de-primeiro-estabelecimento-matriz). Alterações e baixa também seguem processos cadastrais específicos da [REDESIM/CNPJ](https://www.gov.br/pt-br/servicos/inscrever-ou-atualizar-cadastro-nacional-de-pessoas-juridicas).

### B3. Conta bancária, tesouraria e PSP

- [ ] Abrir conta empresarial em nome da pessoa jurídica Nice Car, após constituição/regularização e aprovação do banco; não usar conta pessoal nem misturar caixa da CodeMatrix.
- [ ] Verificar poderes dos representantes, KYC/beneficiário final, documentos societários, endereço, atividade, origem de recursos e exigências do banco.
- [ ] Definir política de pagamentos, alçadas, dupla aprovação, cartões corporativos, reembolso, adiantamentos, caixa mínimo e conciliação.
- [ ] Configurar pagamentos, recebimentos, impostos, folha e PSP em cadastros/contas coerentes com a entidade contratante.
- [ ] Criar plano de contas e centros de custo separados: SaaS, emergência, marketplace futuro, tecnologia compartilhada, marketing e despesas corporativas.
- [ ] Definir empréstimos, aporte de capital, adiantamento ou mútuo CodeMatrix↔Nice Car apenas por instrumento e contabilização aprovados.
- [ ] Definir política para saldos de clientes, estornos, chargebacks, reserva operacional e pagamentos a prestadores.
- [ ] Criar fechamento mensal com extrato bancário, PSP, documentos fiscais, contas a pagar/receber e razão contábil reconciliados.
- [ ] Não receber, custodiar ou repartir dinheiro em nome de terceiros sem análise do PSP, jurídico e regulatória do fluxo proposto.

### B4. Contratos e relações com a CodeMatrix

- [ ] Listar contratos de clientes SaaS, consumidores, parceiros de campo, fornecedores, PSP, cloud, telecom, marketing, seguros e consultores.
- [ ] Classificar cada contrato: permanece com CodeMatrix, será novado/cedido, será encerrado ou precisará de novo contrato. Verificar consentimento da contraparte e cláusulas de cessão/controle.
- [ ] Preparar contratos intercompany para serviços compartilhados: desenvolvimento, suporte, hospedagem, segurança, financeiro, marca, vendas e atendimento.
- [ ] Estabelecer preço, forma de cobrança, SLA, propriedade de entregáveis, confidencialidade, segurança, subcontratação, auditoria, continuidade e saída de cada serviço intercompany.
- [ ] Criar política de preços e evidências para operações entre partes relacionadas, com apoio contábil/tributário.
- [ ] Definir propriedade e manutenção de clientes/leads, suporte de primeiro e segundo nível, reclamações e passivos originados antes/depois da separação.
- [ ] Formalizar cessão, licença ou titularidade da marca Nice Car; definir uso, território, exclusividade, prazo, qualidade, royalties e sublicença.
- [ ] Avaliar situação de marca e pedidos no INPI; mudanças de titularidade e licenças devem seguir o procedimento aplicável. [INPI — licença e cessão de marca](https://www.gov.br/inpi/pt-br/servicos/contratos-de-tecnologia-e-de-franquia/tipos-de-contratos) · [Transferência de titularidade](https://www.gov.br/pt-br/servicos/solicitar-a-transferencia-de-titularidade-de-registro-de-marca?id=9379&origem=servico)

### B5. Propriedade intelectual e ativos digitais

- [ ] Inventariar código-fonte, repositórios, histórico Git, documentação, designs, domínios, marcas, conteúdo, bases e modelos de dados, certificados e materiais comerciais.
- [ ] Confirmar cadeia de titularidade: empregados, fundadores, prestadores, freelancers, licenças open-source, componentes de terceiros e ferramentas de IA.
- [ ] Definir quais ativos pertencem à CodeMatrix, Nice Car ou terceiro e o instrumento de licença/cessão compatível com a estratégia.
- [ ] Atualizar contratos de trabalho e prestação de serviços sobre confidencialidade, direitos autorais, invenções e devolução de ativos conforme análise jurídica.
- [ ] Transferir ou delegar repositórios e pipelines somente com titularidade, permissões, histórico, segredos e continuidade documentados.
- [ ] Registrar/dominar domínios, DNS, contas de nuvem, stores móveis, analytics, e-mail, certificados e perfis públicos em contas corporativas controláveis.
- [ ] Manter inventário de dependências, licenças de software, fontes de dados automotivos e restrições de redistribuição.

### B6. Dados, LGPD e continuidade

- [ ] Mapear quais dados e finalidades cada empresa terá após separação; não transferir a base inteira por conveniência.
- [ ] Definir controlador, operador e suboperadores para cada finalidade com base nas decisões e operações reais.
- [ ] Avaliar base legal, transparência, direitos dos titulares, compatibilidade da finalidade, retenção, segurança e eventual necessidade de comunicação/novo consentimento.
- [ ] Criar plano de migração/exportação por conjuntos, minimização, validação, trilha de auditoria, janela, rollback e eliminação segura de cópias.
- [ ] Revisar avisos de privacidade, contratos de tratamento, fornecedores, registros das operações e processo de incidente para a nova configuração.
- [ ] Separar ou compartilhar autenticação, bancos, buckets, logs e backups com controles por empresa; documentar retenção e acesso pós-migração.
- [ ] Definir quem atende solicitações de titulares e incidentes sobre dados antigos e novos durante e depois da transição.
- [ ] Fazer avaliação de impacto quando apropriado ao risco do tratamento e à escala da rede global de consumidores, veículos e localização.

Mudança de controlador, finalidade, compartilhamentos, duração ou configuração de tratamento pode alterar os direitos e expectativas dos titulares; avaliar caso a caso conforme LGPD e orientações aplicáveis da [ANPD](https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados).

### B7. Pessoas, folha e governança

- [ ] Definir se empregados serão contratados pela Nice Car, transferidos conforme procedimento jurídico ou permanecerão na CodeMatrix prestando serviços sob contrato.
- [ ] Revisar contratos de trabalho, convenções coletivas, benefícios, folha, eSocial, FGTS, INSS, saúde e segurança ocupacional e responsabilidades de empregador.
- [ ] Definir contratos e pagamentos de sócios/administradores e política de conflito de interesses.
- [ ] Criar matriz de aprovação para contratos, pagamentos, contratação, acesso a dados, incidentes e lançamentos.
- [ ] Definir canal de ética, registros societários, atas, procurações, guarda documental, procurações eletrônicas e calendário de renovação.
- [ ] Separar processos de suporte, atendimento a consumidor, reclamações, reembolsos e responsabilidade por incidentes.

### B8. Seguros, riscos e conformidade operacional

- [ ] Refazer análise de risco quando muda entidade, contratante, atividade, volume, território ou participação de parceiros.
- [ ] Obter propostas para responsabilidade civil, erros e omissões/tecnologia, cyber, acidentes, danos a veículos sob guarda e coberturas específicas, quando disponíveis e adequadas.
- [ ] Confirmar por escrito atividades, entidades, parceiros, exclusões, franquias, território, limites e período de cobertura.
- [ ] Atualizar contratos e protocolos de qualificação, segurança rodoviária, guincho, bateria, borracharia e atendimento de veículos elétricos.
- [ ] Criar continuidade operacional: substituição de cloud/PSP, exportação de dados, runbooks, recuperação, contato de emergência e saída da CodeMatrix como prestadora.
- [ ] Atualizar termos, política de reembolso e canais de defesa do consumidor para a entidade efetivamente responsável.

### B9. Teste de independência operacional

- [ ] A Nice Car consegue faturar, pagar, conciliar, contratar, dar suporte e cumprir obrigações sem acesso informal a contas pessoais ou credenciais da CodeMatrix?
- [ ] A nova entidade é titular ou licenciada de forma documentada para marca, código, dados, domínio, contas de loja, contratos e sistemas necessários?
- [ ] Existem administradores próprios, contas nominativas, MFA, recuperação, logs e processo de revogação?
- [ ] É possível operar e recuperar o serviço se a CodeMatrix deixar de fornecer um serviço compartilhado?
- [ ] Relatórios financeiros distinguem receita, passivos, custos compartilhados, impostos, reembolsos e saldos de terceiros?
- [ ] Clientes, consumidores, prestadores, fornecedores e trabalhadores foram informados ou tiveram contratos atualizados quando necessário?
- [ ] A auditoria confirma ausência de mistura não documentada de caixa, contratos, dados, acessos, ativos e responsabilidades?
- [ ] Há plano de retorno/continuidade e responsáveis por transição, comunicação e incidentes?

### B10. Gate futuro para constituir ou separar

- [ ] Aprovação documentada dos sócios e decisão sobre forma societária.
- [ ] Parecer jurídico societário/contratual e parecer contábil-tributário atualizados para a estrutura e localidade escolhidas.
- [ ] Modelo financeiro independente, capital de giro, orçamento, obrigações e capacidade de suportar custos de operação separada.
- [ ] Inventário de ativos, passivos, contratos, pessoas, dados, propriedade intelectual e licenças com destino aprovado.
- [ ] Plano de constituição/registro, CNPJ, cadastros, documentos fiscais, licenças, conta bancária, PSP e contabilidade.
- [ ] Plano de transição aprovado, incluindo datas, comunicações, dados, pagamentos, suporte, migrações, contingência e critérios de retorno.
- [ ] Aceite de segurança, privacidade e operação da nova entidade antes de transferir produção ou começar faturamento.

## C. Registros de execução

Para cada teste ou item futuro, registrar:

| Campo | Preenchimento |
|---|---|
| ID do item / seção |  |
| Responsável e aprovador |  |
| Ambiente e data |  |
| Resultado (aprovado / falhou / não aplicável) |  |
| Evidência |  |
| Risco ou pendência |  |
| Correção, responsável e prazo |  |
| Decisão de go/no-go |  |

