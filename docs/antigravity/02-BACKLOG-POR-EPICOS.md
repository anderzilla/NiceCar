# Backlog executável por épicos

Cada item abaixo deve virar uma tarefa pequena no [modelo](03-MODELO-DE-TAREFA.md). Não implemente o backlog inteiro num único prompt.

## AG-01 — arquitetura greenfield e ADRs
Converter o blueprint em decisões confirmadas: aplicações/deploys, runtime/frameworks suportados, contratos, módulos, dados, autenticação e infra. Produzir diagramas e ADRs, mantendo demo intacto. Aceite: dependências por camada verificáveis; opções e decisões humanas bloqueantes registradas.

## AG-02 — scaffold limpo, CI e ambientes reproduzíveis
Criar aplicações/pacotes novos conforme AG-01, sem misturar demo: API, worker, web por público, apps móveis, contratos, tokens e configs. Aceite: apps compilam separadamente e boundaries arquiteturais são verificadas em CI.

## AG-03 — identidade, tenant, unidade e RBAC
Autenticação, sessão, empresas/unidades, associação, perfis, permissões, escopo e serializer. Aceite: matriz de allow/deny; teste cruzado entre tenants; leitura sensível auditada; sem vazamento de valores (RN-80–83).

## AG-04 — consumidores, empresas e veículos
PF/PJ, frota e subusuários, veículos, acesso por convite/autorização, histórico e correção. Aceite: isolamento entre prestadores e direitos de acesso/revogação demonstrados.

## AG-05 — catálogo, descoberta e agenda
Serviços, especialidades, área/horários, pesquisa, slots concorrentes e criação de solicitação. Aceite: não há dupla reserva; busca só divulga dados públicos aprovados; indisponibilidade tem estado claro.

## AG-06 — atendimento, OS e aprovações
Separar solicitação, orçamento, agendamento, serviço rápido e OS; implementar máquina de estados, preço snapshot, check-in/out, fotos, extras e timeline (RN-10–20, ST-01–09). Aceite: aprovações têm ator/evidência; não finaliza com extra pendente.

## AG-07 — app/portal e comunicação
Experiência equipe em celular/PWA; portal multiestabelecimento; status, aprovações, notificações/preferências e histórico. Aceite: testes por papel/relacionamento e fluxos de celular; nenhum histórico externo aparece sem autorização.

## AG-08 — operação da oficina
Estoque por movimentos, consumo/ficha técnica, contas a receber/pagar, caixa, DRE básico, sócios, comissão e relatórios (RN-50–72). Aceite: Decimal, lançamentos append-only, reconciliação e acesso financeiro verificado.

## AG-09 — consola admin NiceCar
Cadastro/verificação/suspensão, suporte, moderação, configuração, catálogo e métricas agregadas. Aceite: identidade interna separada, MFA, acesso temporário justificado e trilha auditável.

## AG-10 — SaaS e catálogo de módulos
Planos versionados, contratos, assinatura, trial/inadimplência/cancelamento, limites e entitlement por tenant. Aceite: RBAC + entitlement no servidor; mudança idempotente; downgrade preserva/exporta histórico.

## AG-11 — prestadores independentes e despacho
Perfis, documentação, disponibilidade, regiões, solicitação, aceite, localização durante atendimento, chegada, conclusão e contestação. Aceite: fluxo de exceção, segurança do usuário e preço aprovado antes do serviço.

## AG-12 — PSP, ledger, conciliação e payout
Intents, webhooks, idempotência, split/fee, reembolsos, chargebacks, reserva e repasse. Aceite: sandbox, eventos duplicados/fora de ordem, saldo conciliado e operação auditável; só após decisões pendentes aprovadas.

## AG-13 — segmentos especializados
Construir capacidades em ondas: (a) lavacar/estética; (b) martelinho/autoelétrica; (c) mecânica nacional/importados; (d) elétricos/borracharia; (e) performance/luxo. A ordem deve ser revalidada comercialmente. Aceite de cada segmento: especialista consultado, fluxo de domínio, modelo de dados, permissão, critério de aceite e teste de regressão. Segurança de alta tensão exige gate técnico próprio.

## AG-14 — LGPD e segurança operacional
Inventário/finalidade/retention, exercício de direitos, contratos, resposta a incidente, threat model, dependências, acesso e logs. Aceite: política e processo revisados por responsáveis; teste de autorização e descarte/anonimização conforme regra definida.

## AG-15 — prontidão de produção e piloto
Observabilidade, SLO, backup/restauração, deploy rollback, suporte, treinamento, acessibilidade, carga e ensaio de usuário. Aceite: runbooks testados, piloto aprovado e sem bloqueadores críticos.

## Regras de pronto para cada épico

Usar [checklist de aceite](05-CHECKLIST-DE-ACEITE.md). Épico não é pronto só porque sua tela existe: requer fluxo ponta a ponta, autorização, falha tratada, testes, documentação e operação aplicáveis.
