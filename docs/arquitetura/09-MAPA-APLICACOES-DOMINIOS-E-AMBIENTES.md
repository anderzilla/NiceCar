# 09 — Mapa de Aplicações, Domínios, Identidade, Entitlements e Ambientes

**Data:** 07/12/2026  
**Referência principal:** [docs/11-ESTRATEGIA-TECNICA-NICECAR.md](../11-ESTRATEGIA-TECNICA-NICECAR.md)  
**Estado:** especificação arquitetural consolidada para início da implementação (não comprova funcionalidades de negócio implementadas).

---

## 1. Mapa de aplicações e responsabilidades

| Aplicação | Tipo / Stack | Público | Responsabilidade exclusiva | Grupo de rotas na API |
|---|---|---|---|---|
| `apps/site-prestador` | Web (Next.js / React) | Prestadores (B2B) | Site comercial: proposta de valor, planos, módulos verticais, demonstração e captação de leads | `/api/v1/public/*` |
| `apps/site-consumidor` | Web (Next.js / React) | Consumidor final (B2C) | Descoberta de prestadores/serviços, conta global, garagem, solicitações e acompanhamento | `/api/v1/public/*`, `/api/v1/consumer/*` |
| `apps/painel-prestador` | Web (Next.js / React) | Equipe do prestador | Gestão empresarial exclusiva do tenant (unidades, equipe, clientes relacionados, OS, estoque, agenda, caixa, relatórios, módulos contratados) | `/api/v1/provider/*` |
| `apps/console-codematrix` | Web interna (Next.js / React) | Equipe interna CodeMatrix | Administração da plataforma, contratos SaaS, assinaturas, entitlements, suporte auditado e operação emergencial Nice Car | `/api/v1/internal/*` |
| `apps/app-consumidor` | Mobile (React Native / Expo) | Consumidor final (B2C) | Conta global móvel, garagem, descoberta, solicitações, aprovações e acompanhamento | `/api/v1/public/*`, `/api/v1/consumer/*` |
| `apps/app-prestador` | Mobile (React Native / Expo) | Equipe do prestador e parceiro de campo | Operação de pátio/balcão (OS, checklists, fila) e, quando autorizado, despacho de atendimento emergencial em campo | `/api/v1/provider/*` |
| `apps/api` | Backend central (Python / FastAPI) | Todas as superfícies | Única autoridade de negócio, autenticação, RBAC, escopo de tenant/unidade, grants, entitlements e acesso ao banco | `/health`, `/api/v1/{public,consumer,provider,internal}/*` |
| `apps/worker` | Jobs assíncronos (Python) | Interno | Processamento de outbox, notificações, integrações externas e tarefas agendadas | Sem exposição HTTP pública |

> **Regra inegociável:** nenhuma aplicação web ou mobile acessa o banco de dados diretamente nem recebe credenciais de banco ou de PSP.

---

## 2. Diagrama lógico de superfícies, API e plataforma de dados

```mermaid
flowchart TB
  subgraph PUBLICO["Superfícies Públicas e Clientes"]
    SP["site-prestador\n(Next.js B2B)"]
    SC["site-consumidor\n(Next.js B2C)"]
    PP["painel-prestador\n(Next.js Tenant)"]
    AC["app-consumidor\n(React Native)"]
    AP["app-prestador\n(React Native)"]
  end

  subgraph INTERNO["Superfície Interna CodeMatrix"]
    CM["console-codematrix\n(Next.js + SSO/MFA)"]
  end

  subgraph BACKEND["Backend Central Compartilhado (Python)"]
    API["apps/api (FastAPI)\n/public | /consumer | /provider | /internal"]
    WRK["apps/worker\n(Outbox / Jobs)"]
  end

  subgraph DADOS["Plataforma de Dados Compartilhada"]
    PG[("PostgreSQL\nSchemas por domínio +\nisolamento por tenant_id")]
    OBJ[("Object Storage\n(futuro, via API)")]
  end

  SP -->|public| API
  SC -->|public + consumer| API
  AC -->|public + consumer| API
  PP -->|provider| API
  AP -->|provider| API
  CM -->|internal + MFA| API

  API --> PG
  API --> OBJ
  WRK --> PG
```

---

## 3. Domínios lógicos do backend (monólito modular)

```mermaid
flowchart LR
  subgraph CORE["apps/api — Domínios Modulares"]
    ID["1. Identidade e Acesso\n(Auth, Sessões, MFA)"]
    SAAS["2. Plataforma SaaS\n(Tenant, Unidades, Planos, Entitlements)"]
    CONS["3. Consumidor e Garagem\n(Perfil global, Veículos, Grants)"]
    REL["4. Relacionamentos\n(Vínculo Consumidor-Prestador)"]
    B2B["5. Núcleo Operacional B2B\n(Clientes, OS, Estoque, Agenda, Caixa)"]
    VERT["6. Módulos Verticais (10)\n(Extensões por Entitlement)"]
    MKT["7. Descoberta / Marketplace"]
    EMG["8. Operação Emergencial Nice Car"]
    FIN["9. Pagamentos e Razão\n(3+ livros financeiros segregados)"]
    PLAT["10. Plataforma Transversal\n(Auditoria, Outbox, Arquivos, Notificações)"]
  end

  ID --> SAAS
  ID --> CONS
  CONS --> REL
  SAAS --> B2B
  B2B --> VERT
  REL --> B2B
  SAAS --> FIN
  EMG --> FIN
  B2B --> PLAT
```

As dez áreas verticais (**Lavacar, Estética Automotiva, Martelinho de Ouro, Autoelétrica, Mecânica Nacional, Mecânica de Importados, Mecânica de Elétricos, Borracharia, Performance e Mecânica de Luxo**) são **módulos de domínio** que estendem o núcleo B2B por composição e contrato — nunca dez bancos, dez backends ou dez apps.

---

## 4. Identidade global, tenants, unidades e compartilhamento

- **`User` (identidade global):** pessoa autenticável única; pode atuar como consumidor e/ou membro (`Membership`) de um ou mais tenants, sem misturar escopos.
- **`Tenant` e `Location` (unidade):** cada prestador administra exclusivamente seu `tenant_id` e suas unidades. Toda query operacional exige `tenant_id` explicitamente.
- **`ConsumerProfile` e `Vehicle`:** pertencem à esfera do consumidor. Placa isoladamente não prova titularidade nem autoriza acesso.
- **`CustomerRelationship`:** vínculo específico entre um tenant e uma pessoa. Não expõe outros prestadores com os quais o consumidor se relaciona.
- **`VehicleAccessGrant`:** compartilhamento explícito, mínimo, com finalidade declarada, vigência e revogação auditável. A regra padrão é **zero visibilidade cruzada** entre prestadores.
- **Deduplicação:** contas não são fundidas automaticamente por CPF, placa ou telefone compartilhado sem prova de posse/identidade.

---

## 5. Modelo de módulos e entitlements

A autorização server-side de qualquer capacidade especializada exige **dois checks cumulativos**:

1. **Permissão (RBAC):** o usuário autenticado possui papel e escopo de unidade para executar a ação naquele `tenant_id`?
2. **Entitlement (Contrato):** o `tenant_id` possui contrato ativo para o módulo/versão e dentro dos limites vigentes?

Regras de ciclo de vida:
- Desativar um módulo bloqueia novas operações exclusivas daquele módulo, **sem apagar histórico** já registrado e mantendo leitura/exportação conforme política de retenção.
- Falha de cobrança não pode conceder nem manter entitlement indevido além da janela contratual definida.

---

## 6. Mapa de ambientes

| Ambiente | Finalidade | Dados e integrações | Deploy e acesso |
|---|---|---|---|
| **Desenvolvimento (`local` / `dev`)** | Desenvolvimento individual e testes automatizados | PostgreSQL local via Docker Compose (`infra/local`); integrações externas sempre em modo Mock; sem dados pessoais reais | Executado na máquina local; credenciais fictícias via `.env` (nunca versionado) |
| **Homologação (`staging`)** | Validação ponta a ponta, QA, pilotos controlados e testes de migração | Banco dedicado separado de produção; PSP e mensageria em sandbox; dados sintéticos ou piloto autorizado | Deploy automatizado por branch/tag após CI verde; acesso restrito à equipe e pilotos |
| **Produção (`prod`)** | Operação real de clientes e consumidores | Banco gerenciado com backup cifrado, PITR e restauração ensaiada; segredos em Secret Manager; MFA obrigatório no console | Deploy controlado com aprovação, migrações revisadas, observabilidade e plano de rollback |
