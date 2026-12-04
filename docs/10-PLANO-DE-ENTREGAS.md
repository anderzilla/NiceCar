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
- [x] Separação explícita dos entregáveis.
- [x] README apontando para a documentação.

**Aceite documental:** escopo e status distinguem confirmado/proposto/não evidenciado; referências funcionam; nenhum segredo foi adicionado.

## B. Código de produto — não implementado nesta auditoria

### Fundação de repositório
- [ ] Restaurar clone Git correto no workspace e reconciliar com `main`.
- [ ] Manifests de cada app/pacote e scripts coerentes.
- [ ] Configuração de ambiente documentada e `.env.example` sem valores reais.
- [ ] CI e lint/typecheck/test mínimos reproduzíveis.

### Demo de estética
- [ ] Backend, schema/migrations e seed fictício.
- [ ] Autenticação, isolamento de tenant, RBAC e serialização conforme RN-80–83.
- [ ] Clientes PF/PJ, veículos e subusuários.
- [ ] Catálogo, agenda, OS, estados, checklists, timeline e extras aprováveis.
- [ ] App/PWA de execução, portal e aprovações.
- [ ] Estoque, financeiro gerencial, caixa, DRE básico, comissão e auditoria.
- [ ] Marca/white-label dentro do escopo demo.
- [ ] Integrações de pagamento e NF somente mock na demo.

### Expansão de produto
- [ ] Assinatura SaaS e entitlement real.
- [ ] Conta global/relacionamento multiestabelecimento com consentimentos.
- [ ] Console interno separado e controles de suporte.
- [ ] App marketplace para prestador rápido.
- [ ] PSP, ledger, reconciliação, disputas e payouts.
- [ ] Segmentos adicionais aprovados, em ondas; análise especial para elétricos.
- [ ] Clube de fidelidade, parceiros e domínio próprio conforme decisões comerciais.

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
- [ ] E2E do roteiro congelado da demo.
- [ ] Acessibilidade e fluxo móvel nas superfícies previstas.
- [ ] Teste de restauração, webhook duplicado/fora de ordem e conciliação.
- [ ] Revisão LGPD, segurança e teste de invasão antes de produção.

## Ordem de execução sugerida

1. Estabelecer clone correto e CI reproduzível.
2. Confirmar escopo demo e fechar decisões bloqueantes de tenant, consumidor e pagamento.
3. Implementar fundação de segurança/tenant/RBAC antes de dados operacionais.
4. Entregar núcleo e roteiro estética ponta a ponta.
5. Validar piloto e operação; só então contratar, marketplace e novas verticais.
