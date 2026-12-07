# 01 — Limites de Acesso do Console CodeMatrix e da API Central

**Data:** 07/12/2026  
**Estado:** política arquitetural obrigatória desde a fundação.

---

## 1. Separação de audiências na API central (`apps/api`)

Embora `apps/api` seja o backend compartilhado, suas superfícies são segregadas por prefixo de rota, audiência (`aud`) de token, escopos e middlewares de autorização:

| Prefixo | Audiência | Superfícies consumidoras | Regra de isolamento |
|---|---|---|---|
| `/health` | Pública operacional | Orquestradores, load balancers, CI | Retorna apenas status de saúde sem dados sensíveis |
| `/api/v1/public/*` | Anônima / pública | `site-prestador`, `site-consumidor`, `app-consumidor` | Somente catálogo público, vitrine e captação de leads com rate limit |
| `/api/v1/consumer/*` | `nicecar:consumer` | `site-consumidor`, `app-consumidor` | Exige identidade global do consumidor; acesso apenas aos próprios dados, garagem e grants |
| `/api/v1/provider/*` | `nicecar:provider` | `painel-prestador`, `app-prestador` | Exige `membership` ativo no `tenant_id` e unidade + RBAC + entitlement do módulo |
| `/api/v1/internal/*` | `nicecar:internal` | `console-codematrix` | **Rejeita categoricamente** tokens de consumidor ou prestador; exige identidade corporativa CodeMatrix + MFA |

---

## 2. Limites estritos do Console Interno (`apps/console-codematrix`)

1. **Aplicação, domínio e identidade próprios:** nunca hospedado na mesma origem de sessão que `painel-prestador` ou `site-consumidor`.
2. **Nunca herdar papel de dono do prestador:** operadores da CodeMatrix possuem papéis internos específicos (ex.: `platform_admin`, `billing_ops`, `support_agent`, `emergency_dispatcher`, `security_auditor`). Nenhum papel interno herda implicitamente `DONO` de um tenant.
3. **MFA obrigatório e privilégio mínimo:** planejado SSO/OIDC corporativo com MFA obrigatório e sessões curtas.
4. **Concessão temporária para suporte (Break-Glass / Impersonation controlada):**
   - Acesso de suporte a dados de um tenant só ocorre mediante solicitação com **motivo registrado**, **escopo mínimo** (preferencialmente somente leitura), **prazo de expiração curto** e **trilha de auditoria imutável (append-only)**.
   - Proibido editar ordens de serviço, caixa, estoque ou equipe cotidiana do prestador pelo console interno.
5. **Auditoria e alertas:** todas as ações administrativas, alterações de entitlement, ações financeiras e exportações geram eventos append-only com ator, timestamp, origem, motivo e alvo.

---

## 3. Proteção de dados entre prestadores e em serviços emergenciais

- **Sem acesso direto ao banco:** nenhum frontend possui credencial SQL.
- **Zero visibilidade cruzada por padrão:** um prestador jamais vê vínculos, orçamentos, fotos ou histórico de outro prestador apenas porque a placa ou pessoa existe na plataforma.
- **Operação emergencial:** o parceiro de campo recebe somente o escopo mínimo necessário para executar o atendimento aceito, e o rastreamento de localização é restrito à janela do atendimento.
- **Valores monetários:** sempre em tipo decimal exato (`Decimal` / `NUMERIC`), nunca float, e removidos na serialização quando o papel não possui permissão de visualização financeira.
