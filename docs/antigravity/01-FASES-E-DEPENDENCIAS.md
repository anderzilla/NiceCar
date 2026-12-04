# Fases e dependências de desenvolvimento

A ordem abaixo entrega o objetivo completo sem confundir demonstração com produto. Uma fase só avança quando o gate de saída está demonstrado.

| Fase | IDs | Entrega principal | Gate |
|---|---|---|---|
| 0 — baseline e produto | AG-00–01 | localizar demo, validar repositório e fechar decisões bloqueantes | inventário aprovado; alterações existentes preservadas |
| 1 — fundação | AG-02–03 | monorepo executável, ambientes, arquitetura, CI, identidade/tenant/RBAC | build limpo; isolamento e sessão testados |
| 2 — identidade e domínio seguro | AG-03–04 | identidade, tenant, RBAC, consumidores, prestadores e veículos | allow/deny, isolamento e relações testados |
| 3 — operações de oficina | AG-05–08 | catálogo, agenda, OS, portal, app de operação, estoque e finanças | fluxo estética ponta a ponta e experiência mobile |
| 4 — administração e comercial SaaS | AG-09–10 | painel plataforma, planos, assinatura, módulo/entitlement | estado contratual idempotente; papel interno segregado |
| 5 — financeiro e marketplace | AG-11–12 | serviço rápido, PSP, ledger, conciliação, disputa e payout | decisão financeira/jurídica aprovada; sandbox e reconciliação aprovados |
| 6 — segmentos | AG-13 | dez módulos sobre núcleo comum por onda | cada segmento tem especialista, fluxo, dados e testes próprios |
| 7 — privacidade e produção | AG-14–15 | LGPD, observabilidade, backup, hardening e go-live | gates de segurança, operação, suporte e piloto aprovados |

## Dependências

- Tenant/identidade/RBAC antes de qualquer dado multiempresa.
- OS, catálogo e histórico antes de portal completo, comissão ou módulo especializado.
- Planos/entitlements antes de vender módulos digitalmente.
- PSP/KYC/payout antes de cobrança real por serviço rápido.
- Aprovação jurídica e comercial antes de contratos, retenção, taxas ou regras financeiras definitivas.
- Módulo comum não pode duplicar entidades núcleo por vertical.

## Regras de fase

- O MVP de estética é a primeira jornada completa; a arquitetura deve acomodar o restante.
- Integrações começam em sandbox/mock. Produção é gate separado.
- Fases 4–6 podem ser paralelizadas só em branches/tarefas independentes, sem quebrar contratos compartilhados.
- Decisão pendente que não bloqueia uma fase vira configuração/proposta documentada, nunca regra fictícia.
