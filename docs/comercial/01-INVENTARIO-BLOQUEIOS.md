# 01 — Inventário de Bloqueios Comerciais, Jurídicos, Fiscais e de Segurança

**Data:** 07/12/2026  
**Regra:** nenhuma funcionalidade bloqueada por um item abaixo pode ir para produção ou processar cobrança/dados reais antes da aprovação formal do responsável.

| ID | Categoria | Bloqueio | Impacto se ignorado | Responsável / Gate |
|---|---|---|---|---|
| BLK-01 | Jurídico / Fiscal | Definir se a Nice Car atua como **fornecedora principal** ou **intermediadora** na operação emergencial B2C com cobrança direta | Passivo tributário, responsabilidade solidária CDC não coberta, emissão fiscal inválida | Jurídico + Contabilidade + Proprietário (antes de ativar cobrança emergencial) |
| BLK-02 | Fiscal / Contábil | Definir razão social faturadora, regime tributário, municípios/ISS e parametrização para transição da Reforma Tributária (IBS/CBS 2026) | Notas fiscais incorretas e mistura contábil entre SaaS e Emergencial | Contabilidade + Financeiro |
| BLK-03 | Comercial / Financeiro | Selecionar PSP(s) para assinatura SaaS e para operação emergencial (contratos, taxas, estornos, chargeback, liquidação de parceiros) | Impossibilidade de cobrança real e risco de conciliação quebrada | Proprietário + Financeiro |
| BLK-04 | Comercial / Produto | Definir tabela de planos SaaS, precificação dos 10 módulos verticais, trial, inadimplência, downgrade e cancelamento | Automação de faturamento e entitlements sem regra contratual | Proprietário / Comercial |
| BLK-05 | Jurídico / LGPD | Matriz de dados pessoais, papéis controlador/operador, bases legais, prazos de retenção, canal do titular e DPO | Infração LGPD em conta global, garagem, fotos e compartilhamento entre prestadores | Jurídico / Privacidade (antes de produção) |
| BLK-06 | Jurídico / Operacional | Contratos com parceiros de campo emergenciais, verificação de qualificação, seguro, protocolo de segurança (rodovia/alta tensão) e política de reembolso | Risco físico, trabalhista e consumerista na operação emergencial | Jurídico + Operação |
| BLK-07 | Produto / Segurança | Protocolo técnico e de segurança para módulo **Mecânica de Elétricos** (alta tensão) | Risco operacional grave | Especialista EV + Produto |
| BLK-08 | Segurança / Infra | Escolher provedor cloud, região (ex.: Brasil), Secret Manager, provedor OIDC/MFA para `console-codematrix` e política RPO/RTO | Exposição de console interno ou indisponibilidade sem recuperação | Arquitetura + Infraestrutura |
| BLK-09 | Arquitetura Web | Confirmar modelo de hospedagem Next.js (runtime Node gerenciado vs exportação estática em sites institucionais — ADR-005) | Escolha de infraestrutura de deploy web | Arquitetura + Proprietário |
| BLK-10 | Produto / Código | Confirmar se existe código executável de demonstração anterior em outra máquina/repositório (DEC-02) | Possível retrabalho ou divergência com expectativas do piloto | Proprietário |
