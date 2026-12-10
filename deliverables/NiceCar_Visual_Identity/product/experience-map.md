# Mapa da experiência e limites do produto

## Superfícies e domínios

| Superfície | Quem usa | Domínio principal | Limite de responsabilidade |
|---|---|---|---|
| Site consumidor | Público/consumidor | Descoberta, confiança, conteúdo e acesso ao serviço | Não cria atendimento confirmado sem aceite e condições claras |
| App consumidor | Consumidor autenticado | Identidade, garagem, contratação, emergência, acompanhamento e privacidade | Identidade global não torna todo histórico aberto a todos |
| Site comercial do prestador | Dono/gestor de empresa | Apresentação SaaS, módulos, demonstração e contratação | Não é o painel autenticado nem presta serviço ao consumidor |
| Painel web prestador | Dono, gestores e equipe | Administração do próprio negócio | Isolado por tenant, unidade, função e permissão |
| App prestador | Equipe e campo | Tarefas rápidas e execução de atendimento | Não replica tudo do painel; limita dados conforme função e tarefa |
| Console CodeMatrix | Equipe interna CodeMatrix | SaaS, cadastro de prestadores, contratos, módulos, acessos, suporte e auditoria | Não substitui gestão do prestador nem operação de assistência |
| Console emergência Nice Car | Central de operação | Triagem, aceite/dispatch, acompanhamento de parceiros e exceções | Responsabilidade jurídica/fiscal e serviço contratado precisam ser resolvidos |

## Domínios de dados propostos

- **Conta/identidade global:** credenciais e atributos essenciais do consumidor, separadas de cada prestador.
- **Pessoa e veículo:** registro global sob controle de acesso e finalidade; campos compartilháveis precisam de definição específica.
- **Consentimentos e autorizações:** versão, escopo, finalidade, destinatário, timestamps, revogação e evidência.
- **Tenant prestador:** empresa, unidade, contrato, módulos, membros, papéis e políticas próprias.
- **Atendimento do prestador:** OS, orçamento, mensagens, documentos, itens, evidências, pagamento e trilha de auditoria pertencem ao tenant que os criou.
- **Operação de emergência:** pedido, cotação/estimativa, parceiro, despacho, eventos, evidências, cobrança, incidentes e suporte em domínio separado.
- **Financeiro SaaS:** faturas e transações da CodeMatrix separadas do ledger do prestador e da cobrança Nice Car Emergencial.
- **Administração da plataforma:** mudanças privilegiadas com motivo, ator, escopo e registro imutável adequado.

## Compartilhamento e tenancy

O backend comum não implica autorização comum. Aplicar checagem de tenant no servidor para cada leitura/escrita de dados operacionais. A identidade global pode ser vinculada a vários tenants por relacionamento explícito; cada vínculo informa finalidade e nível de acesso. O prestador consulta seu próprio histórico operacional e somente os dados globais necessários a um atendimento autorizado. Acesso CodeMatrix a dados pessoais deve ser justificado e auditável.

O desenho final de controlador/operador, bases legais, retenção e direitos dos titulares depende de finalidade real, contratos e parecer especializado. Esta documentação não é parecer jurídico.

## Catálogo de módulos

O produto prevê dez módulos especializados contratáveis além do core genérico. Os nomes e limites funcionais não aparecem como decisão fechada no material atualmente disponível. Não preencher esses espaços com segmentos inventados. Antes de desenhar configurações finais, aprovar nome, capacidade, permissões, dependências, dados, preço e critérios de ativação de cada módulo.

## Estratégia de lançamento

Seguir Plano 2 até um live test em produção e lançamento inicial para público fechado, com os controles de base do Plano 1 cobertos desde cedo. Após aprendizado e validação do público fechado, avaliar evolução para Plano 3. Isso é planejamento acordado, não confirmação de data ou previsão.

## Monetização — hipótese

A referência comercial em discussão é mensalidade próxima de R$ 250,00, ajustada em R$ 50,00 por módulo contratado. Tratar como cenário de modelagem, não preço, receita, margem ou disposição a pagar já validados. O Figma não deve comunicar preço definitivo até aprovação comercial.
