# Plano de entregas — documentação separada de código

Este plano define categorias independentes. A existência de um item documental não conta como entrega de código, teste ou operação.

## A. Documentação de produto — entregue neste conjunto

- [x] Índice com escopo em camadas e regras de precedência.
- [x] Visão, jornadas e requisitos funcionais.
- [x] Arquitetura e modelo conceitual de dados.
- [x] Perfis e permissões de funcionários.
- [x] Módulos, assinatura, regras comerciais e questões em aberto.
- [x] Pagamentos, marketplace, ledger e repasses.
- [x] Administração, segurança e LGPD.
- [x] Roadmap, riscos e estratégia de testes.
- [x] Auditoria com evidência do repositório e limitações.
- [x] Blueprint greenfield: backend modular, frontends por público, apps móveis, segurança, testes e operação.
- [x] Pacote Antigravity atualizado para usar o blueprint como arquitetura de referência.
- [x] README apontando para a documentação.

**Aceite documental:** escopo e status distinguem confirmado/proposto/não evidenciado; referências funcionam; nenhum segredo foi adicionado.

## B. Código de produto — não implementado nesta auditoria

### Fundação e evolução do demo
- [ ] Revalidar a demonstração no workspace correto e mapear o que pode ser reaproveitado.
- [ ] Restaurar/reconciliar clone Git no workspace, preservar alterações e criar baseline de CI.
- [ ] Manifests de cada app/pacote, scripts e infraestrutura coerentes.
- [ ] Entregar identidade, tenant, RBAC e auditoria antes de abrir dados operacionais.
- [ ] Evoluir a demonstração em fatias verticais com migrações, telas, API, testes e documentação juntos.

### Sistema completo
- [ ] Clientes PF/PJ, conta do consumidor, veículos e relacionamentos autorizados entre prestadores.
- [ ] Catálogo, busca, pedidos, orçamento, agenda, atendimento de oficina e despacho de serviço rápido.
- [ ] OS, checklists, estados, timeline, aprovações e extras.
- [ ] Aplicações web, PWA e portal do consumidor.
- [ ] Estoque, financeiro gerencial, caixa, DRE básico, comissão e auditoria.
- [ ] Administração interna, catálogo e assinatura SaaS, planos e entitlement.
- [ ] Marketplace: PSP, ledger, conciliação, disputas e payout, após decisões comerciais/jurídicas.
- [ ] Módulos especializados adicionais aprovados, em ondas; análise especial para elétricos.
- [ ] LGPD operacional, white-label, notificações e integrações.

**Aceite de código:** critério específico por tarefa, migração revisada, testes e revisão de segurança; não inferir implementação de nomes de diretório ou documentação.

## C. Infraestrutura e operação — não entregue

- [ ] Banco, Redis, armazenamento de mídia e ambientes dev/homologação/produção.
- [ ] Secret manager, TLS, DNS/domínios e processo de rotação de segredo.
- [ ] CI/CD, logs, métricas, alertas, política de backup e restauração ensaiada.
- [ ] Provedores de e-mail/notificação, fiscal e pagamentos após escolha/contrato.
- [ ] RPO/RTO, procedimento de incidente e suporte a usuários.

## D. Testes e validação — não executados nesta auditoria

- [ ] Unitários por regra RN; APIs, RBAC e isolamento tenant.
- [ ] Constraints, Decimal, concorrência de agenda e append-only.
- [ ] E2E do roteiro congelado da demo e dos fluxos do sistema completo.
- [ ] Acessibilidade e fluxo móvel nas superfícies previstas.
- [ ] Teste de restauração, webhook duplicado/fora de ordem e conciliação.
- [ ] Revisão LGPD, segurança e teste de invasão antes de produção.

## Ordem de execução sugerida

1. Revalidar o demo e o checkout Git real sem descartar trabalho.
2. Confirmar decisões bloqueantes de tenant, consumidor e pagamentos.
3. Implementar base técnica e segurança multi-tenant.
4. Evoluir o núcleo operacional de estética com fluxo ponta a ponta.
5. Completar gestão, portal, apps, administração e finanças SaaS.
6. Implementar marketplace e segmentos adicionais após gates de produto, operação e compliance.
7. Realizar validação de produção, recuperação e ensaio com usuários.
