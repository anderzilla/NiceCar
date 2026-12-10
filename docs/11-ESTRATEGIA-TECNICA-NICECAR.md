# Nice Car — estratégia, operação e arquitetura da plataforma

**Versão:** 1.0  
**Data:** 7 de dezembro de 2026  
**Estado:** proposta consolidada para decisão antes do desenvolvimento  
**Escopo:** estratégia de negócio, modelo operacional, arquitetura lógica, dados, segurança, pagamentos, riscos e execução. Não descreve código já entregue.

> **Atualização estratégica:** a sequência aprovada agora é cobrir as salvaguardas do Plano 1, executar o Plano 2 até um lançamento emergencial para público fechado e, após esse marco, iniciar a preparação do Plano 3. O Plano 3 não converte automaticamente o piloto nem libera expansão pública. Fases, gates e critérios estão em [12-PLANO-ESTRATEGICO-EXECUCAO-NICECAR.md](12-PLANO-ESTRATEGICO-EXECUCAO-NICECAR.md).

## 1. Resumo executivo

Nice Car deve ser estruturado como uma plataforma automotiva com dois negócios relacionados, mas com contratos, operações e contas financeiras distintos:

1. **SaaS B2B para prestadores:** gestão empresarial geral, sem depender de um segmento; capacidades especializadas são módulos contratáveis. A CodeMatrix administra a plataforma e os contratos, enquanto cada prestador administra apenas o próprio negócio.
2. **Operação B2C de serviços emergenciais da Nice Car:** consumidor pede socorro, guincho, bateria, borracharia móvel e serviços correlatos. A Nice Car organiza a operação e cobra diretamente do consumidor. A posição contratual exata da Nice Car (fornecedora principal ou intermediadora) precisa ser definida antes de vender esse serviço.

O produto terá **três sites voltados ao público**, **dois aplicativos móveis** e **um console interno CodeMatrix**. Essas superfícies consomem o mesmo backend e a mesma plataforma de dados. Compartilhar infraestrutura não significa compartilhar permissões: cada chamada e cada registro precisam de escopo por identidade, tenant, finalidade e papel.

**Direção recomendada:** manter o monorepo do NiceCar; separar os apps por experiência e implantação; começar com um backend de negócio modular e uma plataforma de dados compartilhada; modelar a identidade global do consumidor separada dos relacionamentos e históricos privados de cada prestador; e entregar primeiro as fundações seguras e o núcleo genérico, antes de lançar os dez segmentos ou pagamentos de marketplace.

## 2. Auditoria de evidências e limites

### 2.1 Arquivos do projeto local

O espelho local do projeto ChatGPT contém `AGENTS.md`, `planejamento-ecossistema-nice-car.md`, `relatorio-auditoria-nice-car.md` e uma pasta `sources/` vazia. O `AGENTS.md` determina que `sources/` seja tratada como referência somente leitura. Não há checkout Git nesse diretório.

### 2.2 Repositório informado

Foi consultado `anderzilla/NiceCar`, branch padrão `main`, pelo conector do GitHub. O README e os documentos existentes descrevem a direção de produto e uma arquitetura greenfield. A auditoria técnica já registrada no repositório informa que, na revisão feita em 4 de dezembro de 2026, os diretórios de aplicações continham apenas placeholders `.gitkeep`; não havia aplicações, schema/migrations, testes executáveis ou infraestrutura validada. O tamanho atual do repositório e o README não são prova de implementação funcional.

O README atual fala em `apps/web-*`, API Python, jobs e apps React Native. A documentação existente define uma plataforma maior que a configuração de superfícies agora explicitada pelo proprietário. Este documento registra a decisão de produto mais recente e esclarece a organização recomendada; itens técnicos anteriores continuam como propostas até confirmação pelo código e por ADR.

**Não foram inspecionados ou executados:** checkout local, estado não publicado, código executável, deploy, serviços cloud, dados de produção, testes, infraestrutura, contas de PSP, contratos ou políticas jurídicas. Portanto, nenhuma capacidade foi classificada aqui como implementada ou pronta.

## 3. Decisões de produto consolidadas

| Tema | Direção atual | Estado |
|---|---|---|
| Mercado e marca | Plataforma automotiva Nice Car da CodeMatrix | Confirmado pelo proprietário |
| Produto B2B | Núcleo empresarial genérico para prestadores automotivos | Confirmado |
| Especialização | Dez módulos verticais habilitam capacidades específicas por contrato | Confirmado; conteúdo e sequenciamento precisam validação |
| Administração da CodeMatrix | Console interno administra plataforma/contratos, não as operações dos prestadores | Confirmado |
| Dados do prestador | Cada empresa administra exclusivamente sua operação e equipe | Confirmado; isolamento precisa ser garantido tecnicamente |
| Identidade do consumidor | Pessoa e veículos podem se relacionar com vários prestadores | Confirmado em intenção; permissões de compartilhamento ainda precisam ser fechadas |
| Superfícies web públicas | Site comercial B2B, site do consumidor final, painel web do prestador | Confirmado |
| Apps móveis | App do consumidor final e app do prestador | Confirmado; alcance de cada app ainda requer priorização funcional |
| Console CodeMatrix | Produto interno separado das superfícies de cliente/prestador | Confirmado; acessa a mesma API e dados por permissões administrativas dedicadas |
| Backend e dados | Um backend central e plataforma de dados compartilhada para as superfícies | Confirmado como direção; desenho físico e tecnologias devem ser verificados no repo/ADRs |
| Emergenciais | Nice Car opera serviços rápidos e cobra diretamente do consumidor | Confirmado em intenção comercial; posição jurídica e fiscal por validar |
| País inicial | Brasil, português e operação em BRL | Hipótese de planejamento baseada no contexto e legislação discutida; confirmar |

### O que as dez categorias significam

1. Lavacar.
2. Estética automotiva.
3. Martelinho de ouro.
4. Autoelétrica.
5. Mecânica nacional.
6. Mecânica de importados.
7. Mecânica de veículos elétricos.
8. Borracharia.
9. Performance.
10. Mecânica de luxo.

As categorias são módulos de capacidade para prestadores completos; não são dez produtos ou bancos isolados. “Mecânica de luxo” pode ser capacidade/pacote operacional de atendimento premium e precisa ser validada como módulo comercial. Borracharia móvel pode aparecer também no catálogo emergencial, com fluxo e contrato diferentes do módulo de oficina.

## 4. Plano de negócio atualizado

### 4.1 Clientes e proposta de valor

| Público | Valor que Nice Car entrega | Quem administra a relação |
|---|---|---|
| Prestador completo (oficina/empresa) | Sistema geral de gestão, com módulos para seu tipo de trabalho, equipe, unidade e operação | O próprio prestador no painel e app; CodeMatrix administra assinatura e plataforma |
| Prestador de campo/serviço rápido da operação Nice Car | Captação e despacho de serviço, regras operacionais, apoio e canal de demanda | Nice Car cadastra/verifica, habilita e acompanha; autonomia operacional depende de contrato |
| Consumidor final | Conta única, garagem veicular, descoberta de prestadores e solicitação/gestão de serviços | Consumidor controla perfil/veículos e relações; prestador vê apenas o escopo autorizado |
| CodeMatrix | Receita de SaaS e, se definido, receita de operação emergencial | Console interno com funções segregadas |

O cliente SaaS é o **prestador**. O cliente B2C é o **consumidor final**. A separação destes papéis deve aparecer em contratos, UI, suporte, relatórios e livros financeiros.

### 4.2 Fontes de receita — hipóteses, não previsões

| Fonte | Hipótese comercial | Evidência ainda necessária |
|---|---|---|
| Assinatura base do SaaS | Mensalidade pelo núcleo de gestão empresarial e suporte padrão | Entrevistas, disposição a pagar, custo de onboarding/suporte e custo de serviço |
| Módulos verticais | Adicionais por capacidades especializadas, evitando cobrar duas vezes por funções do núcleo | Valor por segmento, dependências, frequência e custo de manutenção |
| Unidade/usuário/uso | Limites e planos diferenciados apenas se refletirem custo ou valor | Distribuição real de porte, filiais, equipe, mídia e uso |
| Implantação e personalização | Serviço profissional opcional com escopo e preço separados | Horas, margem, capacidade de entrega e limites de suporte |
| Serviços emergenciais | Preço cobrado por serviço; possível taxa de plataforma/margem conforme posição contratual | Demanda local, taxa de aceite, SLA, custo de atendimento, deslocamento, fraude, seguro, reembolso e tributos |
| Clube/benefícios/parcerias | Possibilidade futura, fora da primeira receita prevista | Economia unitária, contratos, adesão e obrigações de publicidade/fidelidade |

Não se apresentam preços, margens, conversão, volume, participação de mercado nem receita projetada como previsão. A modelagem financeira deve usar cenários explícitos (conservador/base/alto), premissas mensuráveis e análise de sensibilidade depois de obter custos e dados piloto.

### 4.3 Métricas para validar o negócio

- SaaS: ativação até primeiro atendimento, tempo de configuração, uso semanal por papel, retenção por coorte, cancelamento, expansão de módulos, custo de onboarding e margem bruta por conta.
- Emergenciais: pedidos por região/horário/categoria, taxa de aceite e conclusão, tempo até aceite/chegada, cancelamentos, reembolsos, incidentes, custo total por atendimento e margem de contribuição após PSP, atendimento, deslocamento, seguro, tributos e incentivos.
- Consumidor: cadastro verificado, veículo válido, solicitações concluídas, retorno/retenção e exercício de controles de privacidade.
- Qualidade/risco: incidentes de acesso entre tenants (meta zero), discrepâncias de conciliação, disputas, reclamações, chamados por 100 atendimentos e restaurações de backup bem-sucedidas.

## 5. Modelo operacional e limites de responsabilidade

### 5.1 CodeMatrix / Nice Car plataforma

CodeMatrix mantém o produto, disponibilidade, identidade da plataforma, catálogo comercial, planos, módulos, provisionamento, faturamento SaaS, segurança, atendimento de plataforma e console interno. Pode suspender ou alterar entitlements conforme contrato e regras comunicadas. Não edita ordens, vendas, caixa, equipe nem execução cotidiana do prestador completo.

### 5.2 Prestador completo

O prestador controla sua equipe, clientes relacionados, serviços, preços, horários, estoque, orçamento, OS, execução, cobrança direta, documentos operacionais e suporte de primeiro nível ao consumidor de seus serviços. Responde pelas decisões técnicas, execução, preço, orçamento, garantia e informação prestada na sua relação de consumo, nos limites a confirmar juridicamente. O sistema oferece registro e workflow; não certifica competência nem substitui contabilidade, obrigações profissionais ou processo de oficina.

### 5.3 Consumidor final

Controla acesso à conta, declarações de titularidade/autorização de veículos, preferências, solicitações e concessões de compartilhamento. Deve poder consultar, corrigir, exportar quando aplicável e revogar acessos sem invalidar registros que precisem ser conservados por obrigação ou defesa de direitos.

### 5.4 Operação emergencial da Nice Car

É uma operação diferente do SaaS. A Nice Car define cobertura, despacho, triagem, preço, cobrança, suporte, cancelamento, qualidade e contingência; verifica os prestadores de campo e mantém trilha de despacho/serviço. Para o consumidor, a promessa de atendimento é feita pela marca Nice Car e o pagamento é cobrado diretamente pela Nice Car. Isso aproxima o modelo de fornecedor principal/contratante do serviço e pode trazer obrigações de consumo, fiscais, de segurança e responsabilidade mesmo quando a execução seja terceirizada.

**Decisão recomendada para o MVP emergencial:** operar em poucas regiões e poucas categorias, com escopo, disponibilidade e SLA honestos, contratos claros com prestadores, seguro aplicável, protocolos de segurança, suporte humano, fluxo de cancelamento/reembolso, rastreamento consentido e avaliação por atendimento. Não lançar operação 24/7 ou nacional antes de comprovar escala e cobertura.

### 5.5 Limites entre as linhas

| Evento/receita | Parte contratante/fornecedora proposta | Registro financeiro | Não confundir com |
|---|---|---|---|
| Mensalidade SaaS | CodeMatrix/Nice Car conforme entidade contratante | Receita e contas SaaS da CodeMatrix | Receita de serviço da oficina |
| Serviço da oficina completa | Prestador contratante vende e recebe diretamente | Livro/caixa gerencial do tenant; sem trânsito de dinheiro pela Nice Car na fase inicial | Receita emergencial ou saldo marketplace |
| Atendimento emergencial cobrado pela Nice Car | Nice Car como fornecedora principal, hipótese mais consistente com cobrança direta | Livro/conta de liquidação da operação Nice Car; obrigação com parceiro tratada separadamente | Assinatura SaaS |
| Marketplace futuro opcional | Contrato triangular/intermediação a definir | Ledger transacional, taxas, PSP, reservas, estornos e repasses segregados | Caixa do tenant/SaaS |

**Alternativa para emergenciais:** a Nice Car pode agir como agente/intermediadora com contratação direta entre consumidor e prestador, mas isso requer preço/recibo/comunicação coerentes, aceite e documentação jurídica. Não basta escrever “intermediadora” no termo se a operação real, marca, cobrança e promessa ao cliente indicarem outra relação.

## 6. Organização das superfícies e do código

### 6.1 Inventário de produtos

| Superfície | Público e finalidade | Dados/ações principais |
|---|---|---|
| Site 1 — Nice Car para prestadores | Aquisição B2B, informação de planos/módulos, demonstração e contato/contratação quando aprovada | Conteúdo público e leads; sem dados operacionais |
| Site 2 — Nice Car para consumidor | Apresentar serviços/prestadores, busca, abrir pedido/atendimento e acessar a conta do consumidor | Identidade, garagem, descoberta e solicitações autorizadas |
| Site 3 — painel web do prestador | Administração e execução web do negócio contratado | Tenant ativo, unidades, equipe, OS, clientes relacionados, estoque e financeiro próprio |
| Console CodeMatrix — web interna | Administração da plataforma/contratos e operação emergencial da Nice Car | Dados de plataforma e registros de emergência com papéis internos; suporte a tenant mediante concessão auditada |
| App móvel do consumidor | Uso móvel da conta/garagem, descoberta, solicitação e acompanhamento | Mesma identidade e regras do site consumidor |
| App móvel do prestador | Operação em campo/balcão, fila, OS e, para parceiro habilitado, despacho emergencial | Mesmo tenant e permissões do painel; UX por tipo de prestador |

São três sites voltados aos públicos descritos, mais um console interno privado. O console é uma aplicação web de implantação/identidade própria; não é o site de marketing nem o painel de um prestador.

### 6.2 Estrutura recomendada do monorepo

Manter **um repositório de código** enquanto equipe, ciclos e contratos de API se beneficiam de mudanças coordenadas. Separar código entregável de documentação por pastas, pipelines e responsáveis; não misturar documentos de planejamento em pastas de aplicação.

```text
NiceCar/
  apps/
    api/                    # API central e casos de uso do domínio
    worker/                 # tarefas assíncronas/outbox e integrações
    site-prestador/         # site B2B de aquisição
    site-consumidor/        # descoberta e conta do consumidor
    painel-prestador/       # web operacional/administrativa do tenant
    console-codematrix/     # console interno e operação Nice Car
    app-consumidor/         # app móvel do consumidor
    app-prestador/          # app móvel do prestador/parceiro de campo
  packages/
    api-contracts/          # contratos versionados e cliente gerado
    design-tokens/          # tokens visuais realmente compartilháveis
    auth-client/            # integração de identidade, sem regras de autorização locais
    shared-utils/           # utilitários pequenos e sem regra de negócio duplicada
  infra/                    # deploy, provisionamento e operação por ambiente
  docs/                     # produto, arquitetura, ADRs, segurança e operação
  scripts/                  # automação de desenvolvimento/verificação
```

Esta é uma proposta de nomes, não um relato da árvore existente. O repositório atual usa outros nomes de apps e contém placeholders conforme a auditoria já registrada. Antes de mover/adicionar pastas, reconciliar com o estado atual da branch e preservar a demonstração existente.

**Critérios de separação:** cada app deve ter manifesto, configuração, permissões de deploy e verificação próprias; nenhuma UI lê o banco diretamente; contrato comum via API versionada; pacote compartilhado só quando reduz divergência real; módulos verticais vivem como domínios do backend e capacidades/telas no painel/app do prestador, não como dez backends ou dez sites separados. Apps compartilham design tokens e autenticação, mas não compartilham sessões ou permissões implicitamente.

### 6.3 Monorepo versus repositórios separados

| Opção | Benefícios | Custos e riscos | Critério de decisão |
|---|---|---|---|
| Monorepo (recomendado agora) | Contratos/API e apps evoluem juntos; uma revisão pode cobrir mudança vertical; menos overhead de repositório | Pipelines e dependências ficam maiores; fronteiras precisam ser impostas por pacotes e owners | Continuar enquanto releases são coordenadas e equipe/ownership são compartilhados |
| Repos por superfície/domínio | Permissões e ciclos independentes; isolamento de entrega | Versionamento de API e mudanças cruzadas mais lentos; duplicação e gestão de múltiplos repositórios | Separar apenas quando equipe, escala, compliance, cadência ou ownership justificar custo mensurável |

## 7. Arquitetura lógica compartilhada

### 7.1 Domínios do backend

Começar com um **backend de negócio modular** (monólito modular), com contratos internos claros e uma API pública/privada central. Separar serviços executáveis só por pressão operacional medida: escala distinta, limites de segurança, disponibilidade, throughput, equipe ou necessidade de isolamento regulatório. Este desenho não determina linguagem ou framework além das propostas já registradas no repo; verificar ADRs e build antes de fixar tecnologia.

Domínios lógicos sugeridos:

1. **Identidade e acesso:** credenciais/SSO, sessões, MFA, usuários globais e credenciais internas.
2. **Plataforma SaaS:** tenant, unidades, equipe, contratos, planos, módulos, entitlement, limites e estado.
3. **Consumidor e garagem:** perfil global, veículos, titularidade/condutores e concessões de acesso.
4. **Relacionamentos e histórico:** relação consumidor–prestador, finalidade, origem e visibilidade de registros de serviço.
5. **Núcleo operacional do prestador:** catálogo, clientes, agenda, atendimento/OS, orçamento, estoque, fornecedor, funcionários, caixa, contas a pagar/receber e relatórios gerenciais.
6. **Módulos verticais:** dados, processos, relatórios e capacidades especialistas versionados, estendendo o núcleo por composição.
7. **Marketplace/descoberta:** perfis públicos, busca, leads/solicitações, avaliações, moderação e comunicação.
8. **Emergenciais Nice Car:** cobertura, cotação, despacho, parceiro de campo, tracking limitado, execução, suporte e reclamação.
9. **Pagamentos e razão:** cobrança SaaS, recebimentos emergenciais, ledger marketplace futuro, reembolsos, chargebacks, repasses e conciliação, cada qual com livro/conta de negócio segregado.
10. **Plataforma transversal:** notificações, arquivos, integrações, auditoria, relatórios agregados, eventos/outbox, monitoramento e configurações.

### 7.2 Uma API e interfaces distintas

As seis aplicações de interface (quatro web — três sites/painel e console interno — e dois apps móveis) usam APIs e contratos versionados. O serviço identifica aplicação/audiência, pessoa, organização, papel, tenant, unidade, relacionamento e entitlement em cada operação. O frontend pode esconder função indisponível; o backend continua sendo a autoridade. Apps não recebem segredo de provedor e não consultam banco diretamente.

APIs podem ter grupos de rotas/audiências diferentes (`public`, `consumer`, `provider`, `internal`) no mesmo backend para reduzir superfícies e definir scopes. A API interna não deve ficar acessível ao token de consumidor/prestador, ainda que compartilhe host/backend. A administração CodeMatrix exige SSO/MFA e papéis corporativos, sem herdar `DONO` do tenant.

### 7.3 Compartilhamento de banco e isolamento lógico

Atender ao requisito de backend e dados compartilhados com uma **plataforma transacional comum**, sem permitir que aplicações façam acesso direto ou que tabelas globais virem uma lista visível a todos.

Modelo recomendado a validar:

- Um cluster PostgreSQL gerenciado, uma base transacional inicial e schemas/ownership por domínio; separar base física ou serviço futuramente quando requisitos de carga, residência, compliance ou recuperação exigirem.
- Toda entidade operacional pertence a um `tenant_id`; unidades refinam o escopo. Índices/constraints incluem tenant onde aplicável.
- Acesso a dados ocorre via casos de uso/repositórios autorizados. RLS pode ser defesa adicional se compatível com pooling, credenciais e transações; não substitui authorization tests.
- Contas de app/API/worker/migração têm privilégios mínimos e distintos; web e mobile não têm credenciais SQL.
- Dados globais (identidade e veículos) têm serviço/regras próprias; dados relacionais e OS não se tornam globais por terem uma pessoa/placa associada.
- Pagamentos e ledger ficam em domínio/tabelas próprias e com permissões, retenção, auditoria e reconciliação específicas, mesmo no mesmo cluster físico.
- Console interno usa operações administrativas explicitamente autorizadas, não consultas SQL irrestritas em produção.

## 8. Multi-tenancy, identidade global e compartilhamento

### 8.1 Fronteiras

- `Tenant`: prestador/empresa assinante, unidade de isolamento comercial e de autorização.
- `Location`: filial/local operacional; política de acesso e consolidação configurável pelo tenant.
- `User`: conta global autenticável. Uma mesma pessoa pode ser consumidor e membro de um ou mais tenants.
- `Membership`: papel, estado e escopo da pessoa dentro do tenant/unidade.
- `ConsumerProfile`: atributos de conta de consumidor que a pessoa administra.
- `Vehicle`: objeto da garagem com origem, estado e controles de titular/responsável; não usar placa como prova suficiente de identidade ou autorização.
- `VehicleAccessGrant`: acesso por pessoa, veículo, prestador, finalidade, campos/ações, vigência e revogação.
- `CustomerRelationship`: vínculo local entre tenant e pessoa, consentimento/informação apresentados, fonte e estado. Não revela outros prestadores relacionados.
- `ServiceRecord`/`WorkOrder`: registro de prestação pertencente ao prestador que o criou, com autorização específica para compor histórico compartilhável.

### 8.2 Compartilhar com finalidade, não “abrir a base”

A conta global do consumidor não dá a todo prestador acesso ao cadastro inteiro, à lista de oficinas visitadas, mensagens, preços, diagnósticos, fotos, documentos ou histórico completo. A regra padrão é **sem visibilidade cruzada**. O consumidor pode, para um atendimento específico, compartilhar dados mínimos e registros selecionados com um prestador; pode escolher que um resumo técnico autorizado entre no histórico veicular. O compartilhamento deve registrar quem autorizou, para qual prestador/veículo/registro, a finalidade, data, prazo e revogação.

O prestador deve ver a sua própria relação e OS. O administrador CodeMatrix pode gerir vínculos/suporte sem ler conteúdo operacional, salvo concessão excepcional e auditada. Emergência pode exigir base legal e fluxo de dados diferente, mas a urgência não é justificativa para copiar toda a garagem.

### 8.3 Contas duplicadas e verificação

Recomenda-se autenticação com e-mail e/ou telefone verificado, recuperação segura, prevenção de enumeração e reconciliação de duplicatas com prova de posse/identidade. CPF, placa, telefone compartilhado, dispositivo ou endereço não devem, isoladamente, fundir contas automaticamente. Casos de veículo de terceiro, frota, locação, condutor autorizado, transferência e falecimento precisam de fluxos próprios antes de suportar esses cenários.

## 9. Catálogo modular do prestador

### 9.1 Núcleo genérico

O núcleo deve servir a todos sem supor estética, mecânica, elétrica ou pneus: cadastro de clientes relacionados, veículos autorizados, funcionários e perfis, unidades, catálogo/serviços, fornecedores, estoque genérico, atendimento/OS, orçamento/aprovação, agenda/fila, compras, caixa e movimentos, contas a pagar/receber, despesas, relatórios por dia/semana/mês, arquivos, auditoria e notificações.

Relatórios do sistema são gerenciais, com conceitos e escopo claros. Não se anunciam como escrituração, contabilidade fiscal nem folha oficial. Estoque deve distinguir produto/peça/consumível e serviço quando necessário; contas e caixa usam movimentos rastreáveis, ajustes e estornos explícitos.

### 9.2 Módulos verticais

Cada módulo define: público/caso de uso, capacidades ativadas, telas e formulários, campos e eventos, estados, permissões, extensões de OS, relatórios, integrações, retenção, dependências, riscos e critérios de saída. Deve ter versão comercial e compatibilidade de dados/API. Um módulo não altera silenciosamente regras do núcleo nem apaga histórico se for desativado.

```text
Catálogo de módulo -> versão e dependências
Contrato do tenant -> entitlement (estado, vigência, limites)
Identidade + papel + escopo de unidade + entitlement + propriedade do recurso
                  -> autorização server-side da capacidade
```

Permissão responde “esta pessoa pode fazer isso?”; entitlement responde “este tenant contratou esta capacidade?”. Os dois são necessários. Desativar módulo bloqueia novas operações conforme contrato, mas mantém acesso de leitura/exportação do histórico conforme retenção e direitos.

## 10. Serviços emergenciais e operação de campo

### 10.1 Tipos iniciais

Socorro mecânico/elétrico, guincho, troca/recarga de bateria, borracharia móvel e entregas que façam parte da operação. A lista, cobertura, elegibilidade e limites precisam ser confirmados por região; serviços de risco (reboque, bateria de alta tensão, rodovia) exigem prestadores treinados, equipamentos, procedimentos e seguro adequados.

### 10.2 Fluxo operacional

1. Consumidor autenticado escolhe serviço, localização e veículo, e informa apenas dados necessários.
2. Sistema informa área disponível, preço fixo ou estimativa, condições, janela de chegada e limitações; coleta aceite explícito antes da cobrança.
3. A operação valida capacidade/risco e cria atendimento com ID, estado e responsável.
4. Despachante ou regra automática oferece atendimento a parceiro verificado; o parceiro aceita/recusa e recebe escopo mínimo e localização necessária.
5. Consumidor acompanha estado e ETA; localização de prestador só durante janela de serviço e com finalidade transparente.
6. Mudança de escopo/custo requer autorização rastreável antes de execução, salvo protocolo de segurança definido e revisado.
7. Parceiro anexa evidências de chegada/execução; cliente confirma ou abre ocorrência. A confirmação não elimina direitos legais.
8. Nice Car cobra, registra receita/valor devido segundo o modelo contratual, liquida o parceiro, concilia e trata cancelamento, reembolso e disputa.
9. Após conclusão, coleta avaliação e encaminha reclamação ao time responsável.

### 10.3 Riscos específicos

Disponibilidade imprevisível, ETA incorreto, localização exposta, assédio/segurança pessoal, acidente ou dano, fraude de conclusão, preço emergencial abusivo, parceiro sem qualificação, não atendimento, cobrança duplicada, disputa sobre serviço, acidente rodoviário, publicidade que sugere garantia de cobertura e dependência de PSP. Mitigar com operação humana escalável, seleção/renovação de parceiros, protocolos, confirmação de preço, suporte e plano de contingência.

## 11. Pagamentos, ledger e separação financeira

Três livros de negócio separados são recomendados, ainda que armazenados na mesma plataforma de dados:

1. **SaaS CodeMatrix:** mensalidades, módulos, implantação, tributos próprios, inadimplência e reembolso de assinatura.
2. **Emergência Nice Car:** valor pago pelo consumidor à Nice Car, receita/preço do atendimento conforme contrato, custo ou obrigação com prestador, tarifa do PSP, ajuste, tributo, reembolso e chargeback.
3. **Serviço do prestador completo:** valor cobrado diretamente pelo prestador; sistema pode registrar recebimento e apoiar contas/caixa desse tenant, mas Nice Car não reconhece esse total como receita própria.

Marketplace de terceiros é uma quarta modalidade futura, caso seja necessário cobrar por serviços de oficinas dentro da plataforma. Antes disso, validar PSP com split/payout, KYC/KYB, retenções, calendário de liquidação, chargebacks, responsabilidades fiscais, reservas, conciliação e classificação da Nice Car. Não guardar número completo de cartão/CVV; usar tokenização/checkout do PSP. Webhooks precisam autenticação, idempotência e reconciliação contra extrato/estado do provedor. Ledger é append-only, usa reversões e suporta moeda/centavos, referência externa e correlação com contrato/serviço.

Para a emergência com cobrança direta, confirmar se o recibo/nota será emitido pela entidade Nice Car, pelo prestador, ou por ambos para itens diferentes. O fluxo fiscal depende de quem efetivamente vende/presta, dos contratos e do município/regime. O ano de 2026 está na transição da reforma do consumo; obrigações e layouts mudam e precisam de parametrização/validação por contador. A Receita Federal mantém manuais atualizados da [Reforma Tributária do Consumo](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/manuais/reforma-tributaria-do-consumo) e comunicados de implementação. Não codificar alíquota fixa ou regra fiscal deduzida deste plano.

## 12. LGPD, consumo e outros riscos jurídicos

Este plano identifica trabalho jurídico necessário; não conclui parecer ou conformidade.

### 12.1 Proteção de dados

Nice Car/CodeMatrix e cada prestador podem ser controladores distintos para finalidades que decidam, operadores em atividades executadas por instrução ou controladores conjuntos em tratamentos em que decidam juntos. O papel vem da prática, não apenas do contrato. Criar matriz de dados/finalidade/base legal/retentor/compartilhamento, contratos controlador–operador/suboperador, aviso por contexto, contato do titular, gestão de solicitações, resposta a incidente e avaliação de impacto quando indicada. Não usar checkbox genérico para legitimar compartilhamento permanente.

Finalidade, adequação, necessidade, transparência, segurança, prevenção e prestação de contas são princípios explícitos da LGPD. A própria ANPD distingue controlador (decide finalidade e elementos essenciais) de operador (trata em nome e conforme instruções). A [LGPD compilada](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm), o [guia da ANPD sobre agentes de tratamento](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_agentes_de_tratamento_e_encarregado___defeso_eleitoral.pdf) e as orientações da ANPD devem ser conferidas na elaboração de contratos e fluxos.

Dados de perfil, placa/veículo, localização, fotos com pessoas/placas, mensagens, orçamento e histórico requerem minimização, controle de acesso e retenção. A revogação de compartilhamento impede acesso futuro no limite do que for possível, mas não necessariamente elimina registro que uma parte precise guardar por obrigação legal, execução contratual ou defesa de direitos; explicar este comportamento ao titular.

### 12.2 Relação de consumo e marketplace

O Código de Defesa do Consumidor define responsabilidades que dependem de fatos e papéis reais da cadeia. Não presumir que a plataforma está isenta porque o parceiro executa o serviço. A cobrança e a promessa de atendimento sob marca Nice Car aumentam a importância de uma análise formal de fornecedor, responsabilidade por falha, informação, reembolso, oferta, garantia, canal de reclamação e prova de aceite. Consultar [CDC compilado](https://planalto.gov.br/ccivil_03/leis/l8078compilado.htm) e validar termos, publicidade e operação com assessoria jurídica brasileira.

### 12.3 Fiscal, trabalhista e regulatório

Validar emissão de documentos fiscais por entidade/serviço, ISS/tributos sobre SaaS e emergências, retenções, transição IBS/CBS, responsabilidade por pagamento dividido e regime societário. Para parceiros de campo, avaliar relação laboral, seguro, habilitação/qualificação, licenças, trânsito, guincho/reboque, segurança em alta tensão e proteção ao consumidor. Não usar classificação de “autônomo” ou “intermediador” como substituto de análise da realidade.

### 12.4 Segurança, disponibilidade e continuidade

Risco crítico é acesso entre prestadores ou uso indevido da equipe interna. Exigir MFA interno, privilégio mínimo, segregação de ambientes, proteção de segredos, backups cifrados e restauração exercitada, trilha de auditoria, logs sem conteúdo excessivo, rate limits, controle de upload, correlação de eventos, alerta de exportação e resposta a incidentes. Definir RPO/RTO e suporte antes de prometer operação emergencial contínua.

## 13. Alternativas e trade-offs principais

| Decisão | Opção recomendada | Alternativa | Trade-off e critério para rever |
|---|---|---|---|
| Repositórios | Monorepo NiceCar, deploy separado | Repositórios por app/domínio | Monorepo coordena contratos e releases; separar quando equipes/segurança/ciclos forem autônomos |
| Backend | Módulos em um backend inicialmente | Microserviços desde o início | Monólito reduz carga operacional; extrair quando métricas/ownership justificarem |
| Dados | Um cluster/base inicial, schemas e domínios segregados | Bases independentes por produto | DB comum facilita identidade/histórico; dividir por carga, compliance ou recuperação após mensurar |
| Consumidor global | Perfil global + grants/relações explícitos | Cadastro separado por oficina | Perfil global melhora continuidade; exige governança de compartilhamento rigorosa |
| Sites/apps | Três sites públicos + console privado + dois apps | Uma aplicação multiportal ou mais apps | Separar experiências reduz confusão e scopes; compartilha API e contratos |
| Pagamento de oficina | Direto entre cliente e prestador no MVP | Marketplace Nice Car com split | Direto simplifica caixa e obrigação da plataforma; marketplace aumenta conversão possível e risco/complexidade |
| Serviço emergencial | Nice Car como contratante/fornecedora principal se cobrança é direta | Intermediação documentada com contrato cliente–parceiro | Cobrança direta simples para cliente, mas eleva responsabilidade e carga fiscal; escolher após opinião legal e fiscal |
| Primeiro módulo | Validar demo/fluxo de estética existente como candidato | Selecionar segmento após entrevistas | Estética tem material já especificado, não prova mercado; confirmar piloto e preservação do demo antes do build |

## 14. Roadmap e gates de execução

Não estimar calendário antes de inventário do código, equipe, disponibilidade de parceiros e volume. Cada fase começa com owner, escopo, riscos e critérios de saída; uma data não substitui aceite.

### Fase 0 — baseline e decisões de produto

**Entregas documentais:** auditoria atualizada do branch/worktree, mapa de journeys, registro de decisões/ADRs, matriz de dados e responsabilidades, escopo do piloto e modelos de contrato/faturamento a validar.

**Gate de aceite:** confirmar árvore atual do repo; demo correta preservada; arquitetura e papéis aprovados; escolher piloto B2B e região/categoria emergencial; jurídico/contábil aprova desenho de quem vende e cobra emergência.

### Fase 1 — fundação técnica e segurança multi-tenant

**Código entregável:** manifests/build reproduzíveis por app, API central, banco/migrations, autenticação, tenant/membership/unidade, RBAC, entitlements, trilha de auditoria, configuração de ambientes e backup.

**Gate:** pipeline instala e compila apps; testes negativos provam leitura/escrita cruzada negada; token de usuário não alcança rotas internas; restauração de backup demonstrada; revisão de ameaças documentada.

### Fase 2 — núcleo B2B genérico

**Código entregável:** clientes relacionados, veículos autorizados, equipe/permissões, fornecedores, catálogo, atendimento/OS/orçamento/aprovação, estoque, caixa, contas a pagar/receber e relatórios gerenciais mínimos em painel web + app prestador.

**Gate:** prestador piloto opera fluxo completo em ambiente de homologação; dados de outro tenant permanecem invisíveis; ajustes financeiros têm reversão e auditoria; tarefas críticas funcionam nos dispositivos-alvo.

### Fase 3 — um módulo vertical piloto

**Código entregável:** primeiro módulo escolhido baseado em demanda e fluxo verificado; não construir os dez em paralelo. Se estética mantida, migrar regras da demo com testes de compatibilidade, não copiar sem validação.

**Gate:** usuários piloto concluem casos ponta a ponta sem controles externos críticos; módulo pode ser habilitado/desabilitado por entitlement; dados históricos sobrevivem a downgrade.

### Fase 4 — console CodeMatrix e comercial SaaS

**Código entregável:** console interno de contratos, provisionamento, módulos, suporte restrito e auditoria; site B2B de aquisição; assinatura e cobrança SaaS somente após conta financeira definida.

**Gate:** MFA e papéis internos; concessão de suporte com motivo/expiração; ações financeiras sensíveis auditadas; falha de cobrança não concede entitlement incorreto; medição de ativação e suporte.

### Fase 5 — site/app do consumidor e identidade/consentimento

**Código entregável:** conta global, garagem, grants, relacionamentos por prestador, site e app do consumidor, solicitações/compartilhamento e direitos de titular.

**Gate:** mesma pessoa usa ao menos dois prestadores sem vazamento; acesso ao veículo pode ser limitado e revogado; destinatários e finalidades do compartilhamento são visíveis; teste de exclusão/retensão documentado.

### Fase 6 — operação emergencial Nice Car (piloto fechado)

**Código entregável:** cobertura por região, pedido, preço/aceite, dispatch, estados, localização temporária, evidência, cobrança, liquidação a parceiros, suporte e conciliação.

**Gate:** contrato e documento fiscal aprovados; prestadores verificados; simulação de indisponibilidade/cancelamento/reembolso/disputa; conciliação fecha; operação humana cobre exceções; seguro e procedimento adequados confirmados.

### Fase 7 — expansão de módulos e escala

Cada segmento passa por discovery, especialista do domínio, especificação, treinamento, critérios de autorização, piloto e métricas. Veículo elétrico, performance, guincho e mecânica de luxo têm requisitos operacionais/segurança próprios. Marketplace com oficinas e split-payout só entra em fase própria, depois de parecer comercial-jurídico-fiscal e prontidão do PSP.

## 15. Critérios transversais de aceite

- **Isolamento:** nenhum usuário/prestador lê ou altera recurso de outro tenant sem grant válido e auditado.
- **Módulos:** backend valida papel + tenant + unidade + entitlement + estado do recurso; histórico permanece exportável conforme regra.
- **Identidade:** duplicatas não são unidas por correspondência fraca; recuperação e transferência de veículo exigem prova apropriada.
- **Compartilhamento:** grant é escopado, explicado, datado, revogável e testado em todas as superfícies.
- **Financeiro:** ledger append-only, reversões explícitas, moeda/valores precisos, operações idempotentes e conciliação rastreável.
- **Emergência:** preço/estimativa, cobertura, ETA e parceiro são mostrados sem prometer disponibilidade não verificada; suporte e exceções funcionam.
- **Console interno:** MFA, papéis, log de acesso sensível, motivo de suporte, prazo e alerta para exportações.
- **Entregabilidade:** cada app tem build/deploy e documentação de operação próprios; docs distinguem “planejado”, “implementado” e “validado”.
- **Privacidade e consumo:** aviso, base legal, contratos, retenção, canal de direitos e fluxo de reclamação aprovados antes de produção.

## 16. Dependências e perguntas realmente bloqueadoras

Estas respostas desbloqueiam decisões de arquitetura/implementação com impacto elevado. As demais escolhas podem ser tratadas por proposta/ADR reversível.

1. **Emergência — quem contrata e vende?** A Nice Car será a fornecedora principal perante o consumidor (mais coerente com cobrar diretamente), ou agente com contrato direto consumidor–prestador? É necessário definir entidade jurídica, emissão fiscal, reembolso e responsabilidade antes de fluxo de cobrança e publicidade.
2. **Consumidor — qual compartilhamento inicial?** A primeira entrega permitirá apenas compartilhar dados/OS selecionados por atendimento, ou haverá histórico técnico interoperável opt-in? A recomendação é começar com compartilhamento selecionado por grant, pois a autorização genérica não define conteúdo, finalidade e retenção.
3. **Piloto — qual operação provar primeiro?** Confirmar prestador completo/módulo candidato, região e casos reais. A estética aparece no material do demo, mas demanda e estado do código não foram comprovados.
4. **Repositório — qual checkout é fonte de verdade?** O GitHub `main` é oficial, mas a auditoria anterior registra uma demonstração em workspace diferente que não foi reconciliada nesta sessão. Antes de mover/reaproveitar código, localizar o demo atual e comparar branches/estado local.
5. **Conta/legal — qual entidade fatura cada serviço?** Confirmar razão social, regime fiscal, país inicial, municípios/regiões e contador/assessoria jurídica responsáveis. Sem isso, não fixar impostos, documentos fiscais, split ou forma de repasse.

## 17. Decisões reversíveis que podem avançar como proposta

- Monorepo com deploys independentes e documentação em `docs/`.
- API central como monólito modular, sem acesso direto ao banco pelos apps.
- Plataforma transacional PostgreSQL compartilhada com domínios/schemas, tenant scopes e controle por endpoint.
- Quatro superfícies web (três públicas/cliente/prestador e console interno separado) e dois apps móveis.
- Core genérico com módulos por capacidades/entitlements.
- Receita SaaS separada de caixa de oficina e da operação emergencial.
- Primeiro lançamento com poucos módulos e uma região de emergência, sem assumir metas de mercado ou datas.

## 18. Referências normativas e técnicas consultadas

- [Lei Geral de Proteção de Dados — texto compilado (Planalto)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- [ANPD — Guia de agentes de tratamento e encarregado](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_agentes_de_tratamento_e_encarregado___defeso_eleitoral.pdf)
- [ANPD — agentes de tratamento](https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados)
- [Código de Defesa do Consumidor — texto compilado (Planalto)](https://planalto.gov.br/ccivil_03/leis/l8078compilado.htm)
- [Receita Federal — Manuais da Reforma Tributária do Consumo](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/manuais/reforma-tributaria-do-consumo)
- Repositório do produto: [NiceCar no GitHub](https://github.com/anderzilla/NiceCar), branch `main`; documentação especialmente `docs/00-INDICE-E-ESCOPO.md`, `docs/09-AUDITORIA-TECNICA.md`, `docs/10-PLANO-DE-ENTREGAS.md` e `docs/arquitetura/08-DECISOES-ARQUITETURAIS.md`.

---

**Status final desta análise:** plano pronto para orientar decisões e especificação. O desenvolvimento deve começar somente depois do gate de baseline e das perguntas bloqueadoras pertinentes. Esta análise não implementa código nem infraestrutura; as recomendações permanecem propostas até aprovação e validação no repositório.
