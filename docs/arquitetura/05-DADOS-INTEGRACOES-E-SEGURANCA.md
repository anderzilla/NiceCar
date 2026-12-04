# Dados, integrações e segurança

## Identidade e multi-tenancy

Uma identidade pode ter memberships distintos: consumidor, empresa/prestador e unidade. Autorização exige sessão válida + tenant/unidade + permissão/RBAC + ownership/relacionamento + entitlement quando aplicável. Console interno NiceCar usa políticas separadas, MFA e acesso de suporte temporário.

Toda leitura e escrita valida tenant no servidor. RLS em PostgreSQL pode ser defense-in-depth, nunca controle único: testar connection pooling, contexto de tenant, políticas default-deny, role sem superuser/bypass e falha fechada. Sem prova sob pooling, não ativar RLS como premissa.

Conta global e histórico compartilhado entre prestadores dependem de decisão e autorização; não compartilhar por padrão.

## Persistência e arquivos

- PostgreSQL para transações; migrations revisadas e compatíveis com deploy progressivo.
- Módulos são donos das tabelas e índices do seu domínio.
- Dinheiro Decimal + moeda; ledger de marketplace separado das finanças da oficina.
- PII com finalidade, classificação, controle e retenção definidos.
- Object storage privado; URL assinada curta; validação de tipo/tamanho e política de expurgo.
- Cache não é fonte de verdade; chaves incluem escopo e versão.

## Integrações

Ports por capacidade: pagamentos, fiscal, storage, e-mail, push, SMS/WhatsApp e mapas. Adapters definem timeout, retry/backoff, idempotência, logs redigidos e modo sandbox/mock. Não chamar PSP dentro de transação longa. Outbox conecta commit a efeito assíncrono. Webhooks autenticam assinatura, timestamp/origem e protegem replay/duplicata.

## Segurança e LGPD

Threat model por fronteira; MFA e privilégio mínimo; gestão/rotação de segredos; rate limits; defesa contra enumeração; validação de uploads; CSP/CSRF/CORS; logs sem credenciais ou PII desnecessária; auditoria de mutação e leitura sensível; correção histórica por evento compensatório.

Antes de produção: inventário de dado/finalidade/base legal, canais de titular, retenção/descarte, subprocessadores, resposta a incidente e revisão especializada LGPD. Usar dados fictícios em seed, screenshot, prompt e testes.
