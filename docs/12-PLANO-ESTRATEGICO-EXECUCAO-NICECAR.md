# Nice Car — planejamento estratégico de execução

**Versão:** 1.0  
**Data:** 7 de dezembro de 2026  
**Estado:** plano estratégico aprovado como direção pelo proprietário; decisões jurídicas, fiscais e de fornecedores permanecem sujeitas às validações indicadas  
**Referência:** [Estratégia, operação e arquitetura da plataforma](11-ESTRATEGIA-TECNICA-NICECAR.md)

> Checklists detalhados: [live test em produção e prontidão para futura independência](13-CHECKLIST-PRODUCAO-E-FUTURA-INDEPENDENCIA-NICECAR.md). A seção de independência é preparação documental, não uma decisão de constituir ou separar empresa agora.

## 1. Direção aprovada

O Nice Car seguirá uma estratégia em três movimentos:

1. **Cobrir integralmente as salvaguardas do Plano 1:** lançar primeiro as fundações SaaS, segurança, privacidade, contratos, infraestrutura e governança. Enquanto os requisitos da operação emergencial não forem aprovados, não aceitar pedidos nem pagamentos emergenciais em produção.
2. **Executar o Plano 2 até o lançamento inicial para público fechado:** a Nice Car será estruturada para atuar como fornecedora principal dos serviços emergenciais que vende e cobra diretamente, começando com região, categorias, parceiros e volume limitados. A ativação depende dos gates deste documento.
3. **Após o lançamento fechado, iniciar a preparação do Plano 3:** desenhar e validar uma modalidade marketplace/intermediadora, sem alterar automaticamente o modelo do Plano 2. A migração ou coexistência só ocorrerá após pareceres, contratos, pagamentos, fiscais, experiência do consumidor e controles operacionais aprovados.

O lançamento fechado é um marco de aprendizado e validação, não uma autorização para expansão pública ampla. Não representa previsão de prazo, receita ou demanda.

## 2. Escopo e princípios de proteção

- O SaaS B2B e a operação emergencial B2C são linhas de negócio relacionadas, com contratos, livros financeiros, conciliação e métricas separados.
- O prestador administra apenas o próprio tenant e responde pela sua operação independente. A operação emergencial da Nice Car tem seus próprios parceiros, procedimentos e atendimento.
- O consumidor recebe informação clara sobre quem vende, executa, cobra, emite o documento fiscal e atende reclamações em cada pedido.
- A arquitetura pode compartilhar API e banco, mas cada acesso é limitado por identidade, tenant, finalidade, papel e autorização vigente.
- A conta global do consumidor não autoriza o compartilhamento irrestrito de perfil, veículos, localização ou histórico entre prestadores.
- Contratos e avisos devem refletir a operação real; não substituem controles ou afastam direitos legais.
- Recursos de alto risco — especialmente trabalho em alta tensão — permanecem desativados até aprovação técnica e operacional específica.
- Nenhum fornecedor, tecnologia, preço, prazo ou projeção deste plano é considerado contratado ou comprovado até haver evidência.

## 3. Fases e gates

| Fase | Objetivo e entregáveis | Gate para avançar |
|---|---|---|
| **0 — Governança e decisões** | Registrar este plano; proteger `main`; definir responsáveis por produto, segurança, privacidade, operação e finanças; abrir decisões ADR para cloud, OIDC, hosting, pagamentos, planos e emergência. | Donos e decisões registradas; branch protection e CI obrigatória ativas; riscos e premissas visíveis no backlog. |
| **1 — Fundação SaaS protegida (Plano 1)** | Ambientes isolados; identidade de console com MFA; banco gerenciado, segredos, backups e restauração; isolamento multi-tenant; avisos e contratos SaaS; planos base + módulos; ambiente de testes com integrações simuladas; canal de direitos e inventário de dados. | Acesso indevido entre tenants bloqueado por testes; restauração praticada; papéis e entitlements aplicados na API; termos/preços compreensíveis; dados de teste sem dados reais; responsáveis operacionais definidos. |
| **2 — Preparação da operação Nice Car (Plano 2)** | Escolher entidade contratante/faturadora por serviço; parecer jurídico e fiscal; matriz de documentos fiscais por município/regime/atividade; PSP e contas/relatórios separados; contratos dos parceiros; verificação de qualificações; seguro; tabela de cobertura, preço, cancelamento e reembolso; atendimento humano, despacho e contingência; política de dados emergenciais. | Pareceres assinados por profissionais habilitados; operação, tela, contrato, cobrança e documento fiscal coerentes; PSP validado em sandbox; parceiro e cobertura adequados; procedimentos de incidentes, suporte, reembolso e conciliação ensaiados. |
| **3 — Piloto operacional fechado (Plano 2)** | Lançar para grupo convidado e limitado, em uma área e poucas categorias; começar com despacho supervisionado; observar cada atendimento e registrar tempos, aceite, conclusão, reclamações, reembolsos, incidentes e custo. | Critérios da seção 5 atendidos; nenhum incidente crítico aberto; conciliação sem divergências não explicadas; capacidade de suporte e parceiros comprovada; decisão formal de continuar, corrigir ou suspender. |
| **4 — Preparação do marketplace (Plano 3)** | Após o lançamento fechado, iniciar desenho jurídico, fiscal, financeiro e de produto para intermediação: quem contrata, define preço, recebe, emite documento fiscal, atende e assume cada obrigação; onboarding/KYB de prestadores; PSP com split/repasse se aprovado; ledger, estornos, chargebacks e conciliação; consentimentos, dados, contratos e telas. | Pareceres e análise do PSP confirmam o modelo e os fluxos; contratos e interface refletem a intermediação; cada prestador pode operar e faturar corretamente; reconciliação e suporte testados em sandbox/homologação. |
| **5 — Decisão de coexistência ou migração** | Comparar Plano 2 e Plano 3 por categoria, região e jornada. Decidir se a operação permanece fornecedora, se determinadas categorias passam a marketplace ou se há coexistência segregada. | Aprovação executiva documentada; plano de transição por serviço; comunicação clara aos consumidores e parceiros; nenhuma mudança retroativa de parte contratual, cobrança ou responsabilidade. |

As fases podem ter trabalho preparatório em paralelo quando isso não antecipa atividades dependentes. O gate é por evidência, não por data estimada.

## 4. Resolução dos bloqueios no plano

| Bloqueio | Direção no Plano 2 até o lançamento fechado | Condição para o Plano 3 |
|---|---|---|
| **BLK-01 — posição da operação emergencial** | Nice Car como fornecedora principal nas categorias que efetivamente vende, despacha e cobra, sujeita a parecer jurídico e consistência operacional. | Avaliar intermediação apenas para fluxos em que o prestador seja de fato o fornecedor e o consumidor entenda essa relação. |
| **BLK-02 — entidade e tributos** | Definir entidade faturadora e tratamento por serviço/município/regime com advogado e contador; parametrizar regras fiscais versionadas, não alíquotas presumidas. | Revalidar obrigações da plataforma e do prestador no modelo intermediado, incluindo documentos fiscais e mudanças tributárias. |
| **BLK-03 — PSP** | Sandbox primeiro. Cobranças SaaS e emergenciais segregadas em perfis/contas e conciliação; pagar parceiro por contas a pagar no piloto, sem custódia/split de fundos de terceiros. | Selecionar PSP que suporte onboarding, liquidação/split, estorno, chargeback, reservas e conciliação; validar classificação e responsabilidades com PSP e assessoria. |
| **BLK-04 — planos e módulos** | Núcleo genérico SaaS mais módulos verticais contratáveis; publicar condições, limites, renovação, inadimplência, cancelamento e downgrade. Validar preço com prestadores. | Manter assinatura SaaS separada de comissões/taxas marketplace; comunicar cada cobrança com clareza. |
| **BLK-05 — LGPD e DPO** | Mapa de dados e finalidades, papéis controlador/operador por fluxo, avisos, canal de titulares, retenção, contratos, acesso mínimo e trilha de auditoria. Designar responsável de privacidade/DPO voluntariamente como padrão inicial. | Reavaliar novos fluxos e papéis dos prestadores como vendedores; contratos de compartilhamento e direitos precisam refletir a intermediação. |
| **BLK-06 — parceiros de campo** | Contrato por categoria/região, verificação, qualificação, área, serviço permitido, atendimento, evidências, reclamações, incidente, cancelamento e seguro adequado ao risco. | Criar onboarding de marketplace, verificação recorrente, deveres do prestador, regras de anúncio e processo de suspensão/contestação. |
| **BLK-07 — veículos elétricos** | Desativar intervenções de alta tensão até revisão especializada, equipe qualificada, procedimento, equipamentos, emergência e cobertura aprovados. | Mesma restrição por prestador/categoria; liberar apenas após controles e qualificação verificáveis. |
| **BLK-08 — cloud e segurança** | Escolher provedor por critérios; separar ambientes e credenciais; banco privado/gerenciado, backups testados, Secret Manager, Object Storage controlado por API e MFA. | Dimensionar logs, liquidação e auditoria de marketplace; manter controles e segregação financeira. |
| **BLK-09 — hospedagem Next.js** | Escolher por app: site comercial estático quando adequado; site consumidor e painéis com runtime Node se SSR/sessão protegida exigir. API central continua como backend. | Sem mudança arquitetural obrigatória; revisar requisitos de descoberta, onboarding e pagamentos. |
| **BLK-10 — demo anterior** | Não bloqueia o projeto; manter material encontrado como referência e só reaproveitar código após inspeção e aprovação técnica. | Igual; não condicionar marketplace à existência de demo antiga. |

## 5. Critérios de aceite do lançamento fechado

O público fechado só poderá ser habilitado quando todos os itens abaixo tiverem evidência registrada:

### Jurídico, fiscal e comercial

- Parte fornecedora, entidade faturadora, termos, telas de compra, confirmação, recibo/documento fiscal e canal de suporte contam a mesma relação comercial.
- Advogado e contador revisaram categorias, municípios, contratos, tributos e obrigações de transição aplicáveis na data de início.
- Preço, área atendida, disponibilidade, deslocamento, limites, cancelamento, reembolso e forma de reclamação são apresentados antes da confirmação.
- Prestadores de campo assinaram contratos e tiveram identidade, habilitação pertinente e cobertura exigida verificadas.

### Segurança e privacidade

- Console CodeMatrix usa identidade segregada, MFA e autorização interna; contas de consumidor/prestador não acessam rotas internas.
- Testes negativos comprovam que um prestador não lê dados de outro tenant; dados globais do consumidor só são expostos conforme finalidade e autorização.
- Localização é coletada apenas quando necessária ao atendimento, visível a papéis autorizados e limitada ao período operacional definido.
- Avisos, canal para titulares, retenção, resposta a incidente, acesso de suporte e trilhas de auditoria estão operacionais.
- Backups e restauração foram testados; segredos de produção não estão em ambientes locais ou logs.

### Operação e finanças

- Despacho, aceite, acompanhamento, conclusão, não comparecimento, cancelamento, reembolso, reclamação e incidente foram ensaiados.
- PSP está em produção apenas para o fluxo aprovado; cobranças, taxas, reembolsos e obrigações com parceiros conciliam por operação e período.
- Há atendimento humano durante toda a janela efetivamente prometida e procedimento de contingência quando não há parceiro disponível.
- Não há atividade de alta tensão habilitada sem aprovação própria e rastreável.
- Um responsável pode suspender categoria, região, parceiro ou cobrança se os controles falharem.

### Limites do público fechado

Antes do piloto, registrar em decisão operacional: lista de convidados, região, categorias, horário, capacidade máxima, janela de suporte, limite de pedidos e critério de pausa. Não publicar ampla disponibilidade, cobertura nacional ou SLA 24/7 sem comprovação operacional.

## 6. Métricas e decisões após o piloto

Medir por categoria e região, sem misturar SaaS com operação emergencial:

- pedidos, aceite, conclusão, tempo até aceite/chegada e cancelamento;
- reclamações, reembolsos, incidentes e falhas de parceiro;
- divergências de conciliação e chargebacks;
- custo total por atendimento, incluindo PSP, suporte, deslocamento, parceiro, seguro e tributos;
- satisfação do consumidor e do parceiro;
- solicitações de acesso/eliminação e incidentes de privacidade;
- disponibilidade do sistema, falhas de despacho e chamados de suporte.

Não definir metas numéricas sem baseline. Antes de abrir o Plano 3, a liderança registra os resultados e decide: corrigir o Plano 2, iniciar marketplace em sandbox ou interromper a expansão. Incidentes graves, falhas de segurança, irregularidade fiscal ou incapacidade de atendimento pausam a categoria afetada até remediação.

## 7. Transição ao Plano 3 sem confundir modelos

O início da Fase 4 significa **iniciar a preparação do marketplace**, não converter imediatamente a operação fechada. Durante desenho e validação:

1. Manter o Plano 2 como modelo contratual do piloto já lançado, salvo decisão formal e comunicação apropriada.
2. Modelar o Plano 3 por serviço e região, permitindo que a plataforma tenha operações distintas apenas quando isso for juridicamente defensável e claramente apresentado.
3. Em cada pedido, definir antes da contratação: fornecedor, preço, quem recebe, documento fiscal, execução, suporte, cancelamento, reembolso e tratamento de disputa.
4. Testar onboarding, repasses, estornos, chargebacks, falhas do PSP e conciliação em sandbox antes de dinheiro real.
5. Fazer piloto separado do marketplace com termos, telas e registros próprios. Não converter pedidos em andamento nem alterar retroativamente a parte contratual.
6. Comparar custo, conversão, confiança, qualidade, carga de suporte e exposição operacional com o Plano 2 antes de decidir coexistência, migração ou abandono.

## 8. Responsáveis e dependências

| Frente | Responsável a nomear | Dependência principal |
|---|---|---|
| Produto e gates de lançamento | Proprietário/Product Owner | Aprovação das categorias, região e limites do piloto |
| Jurídico consumidor/contratos | Advogado brasileiro | Fluxos reais de venda, cobrança, parceiros e atendimento |
| Fiscal/contábil | Contador com experiência em serviços e reforma tributária | Entidade, atividades, municípios, regime e emissão fiscal |
| Privacidade e segurança | Responsável interno ou DPO externo, com apoio técnico | Inventário de dados e fornecedores |
| Operação emergencial | Líder de operações | Parceiros, cobertura, plantão, procedimentos e contingência |
| Pagamentos/conciliação | Responsável financeiro/técnico | Modelo contratual aprovado e disponibilidade de sandbox PSP |
| Cloud e identidade | Responsável técnico | Conta empresarial, orçamento, domínio e política de acesso |

Não iniciar cobrança ou atendimento real enquanto as dependências jurídicas, fiscais, de parceiro, segurança ou cobertura necessárias à categoria estiverem pendentes.

## 9. Próxima sequência de trabalho

1. Registrar o Plano 2 como direção para o MVP emergencial e atualizar ADR-005 e inventário de bloqueios, preservando itens como pendentes até haver evidência.
2. Transformar cada fase e gate em épicos/tarefas no backlog, com responsável e evidência de aceite.
3. Fechar a proteção da branch e os responsáveis; escolher cloud/OIDC/hospedagem com comparação registrada.
4. Concluir a fundação SaaS do Plano 1 antes de usar dados reais.
5. Encomendar validação jurídica e fiscal do fluxo emergencial proposto e do fluxo marketplace futuro.
6. Montar operação controlada e executar ensaios com PSP sandbox, contratos, reembolso, suporte, segurança e conciliação.
7. Autorizar o público fechado somente após checklist completo; registrar decisão de lançamento.
8. Depois do lançamento fechado, abrir a Fase 4 do Plano 3 e conduzir sua validação em trilha separada.

## 10. Premissas e limites

- A ordem Plano 1 → Plano 2 → preparação Plano 3 é uma decisão estratégica do proprietário, não uma previsão de prazo.
- “Público fechado” significa acesso restrito por convite e limites operacionais definidos; não equivale a lançamento público geral.
- A hipótese de Nice Car como fornecedora principal decorre da intenção de cobrar diretamente e organizar o serviço. Deve ser confirmada pela operação e por assessoria brasileira.
- O marketplace futuro não é presumido como juridicamente mais seguro nem como mais rentável; sua vantagem e obrigações precisam ser avaliadas.
- Nenhum plano elimina responsabilidade legal. O objetivo é alinhar operação, contratos, controles e comunicação e reduzir riscos evitáveis.
