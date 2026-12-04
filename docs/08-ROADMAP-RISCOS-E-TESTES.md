# Roadmap, riscos e estratégia de testes

## 1. Sequência proposta

| Fase | Entrega | Critério de saída |
|---|---|---|
| 0. Descoberta e baseline | Confirmar estado do código, regras, demo, riscos e dono das decisões | auditoria reconciliada; prioridade MVP aprovada |
| 1. Base técnica | manifests/build, banco/migrations, auth, tenant, RBAC, observabilidade e backup | build reproduzível; testes negativos de tenant/RBAC |
| 2. Núcleo estética | clientes/veículos, catálogo, agenda, OS, checklist, eventos e extras | fluxo operacional crítico passa em homologação |
| 3. Execução e controle | app/PWA, estoque, financeiro gerencial, comissão, auditoria | roteiro da demo comprovado ponta a ponta |
| 4. Portal/white-label | aprovação, acompanhamento, aparência por tenant | isolamento, publicação/rollback e responsividade aprovados |
| 5. Prontidão demo | seeds fictícios, mocks, treinamento, backup/restauração | roteiro completo ensaiado e sem segredo/dado real |
| 6. Comercial SaaS | assinatura, entitlements, cobrança e inadimplência | mudanças de plano idempotentes e auditáveis |
| 7. Marketplace rápido | prestador independente, despacho, PSP, ledger e payouts | validação de produto, operação, fraude, jurídico e conciliação |
| 8. Expansão de segmentos | módulos especializados, um por onda validada | dados, processo, especialistas, permissão e métricas aprovados |

A sequência separa o MVP definido no contexto de expansão comercial. A fase 7 não deve preceder regras de pagamento e operação; mecânica de elétricos exige análise de segurança especializada.

## 2. Riscos prioritários

| Risco | Efeito | Mitigação/aceite |
|---|---|---|
| Ausência de código funcional no baseline atual | plano de execução pode supor entregas inexistentes | restabelecer clone correto, inventariar e rodar verificação quando ambiente pronto |
| Escopo MVP × marketplace × dez segmentos confuso | retrabalho e promessa de produto prematura | manter camadas e decisões explícitas; aprovar primeira persona/segmento |
| Vazamento entre oficinas/veículos | exposição de dados e quebra de confiança | escopo tenant central, testes cruzados e revisão de queries/serializers |
| RBAC apenas visual | ação indevida por API | guard + service scope + serializer; testes permitido/negado |
| Aprovação ou histórico contestado | cobrança/disputa sem prova | snapshot de preço, ator/horário, eventos append-only e evidências |
| Cobrança/repasses divergentes | perda financeira e débito indevido | ledger, idempotência, conciliação, reembolso e reconciliação |
| Dado pessoal excessivo ou retido | risco LGPD | inventário, minimização, prazo e direitos do titular |
| Integrações reais antes de mocks e operação | segredo, indisponibilidade ou custo | providers por interface; demo fictícia; gates para produção |
| White-label inseguro/ilegível | XSS, phishing, UX inacessível | sanitização SVG, lista de slots, contraste e validação por host |
| Testes e script de verificação sem pacotes | falsa confiança e CI quebrado | criar manifests/testes e corrigir roteiro antes de declarar CI saudável |

## 3. Pirâmide de teste prevista

- **Regra de domínio:** service unit test por RN; caminho feliz e violação.
- **Contrato/API:** DTO, idempotência, erros e resposta sem campo vedado.
- **RBAC:** pelo menos um perfil permitido e um negado por endpoint crítico.
- **Isolamento:** usuário/tenant A não lê, altera ou enumera recurso de B.
- **Banco:** constraints, Decimal, append-only e concorrência de slot.
- **Integração:** mocks determinísticos para PSP, fiscal, notificação e storage.
- **E2E demo:** roteiro de sete etapas no `ia/contexto/09-escopo-demo.md`, incluindo troca de marca.
- **Operação:** backup/restauração, falhas/retry, webhook duplicado e reconciliação.
- **Acessibilidade/usabilidade:** fluxos críticos em celular e desktop.

## 4. Política de verificação no estado atual

Não executar testes/build durante esta auditoria: os pacotes de aplicação não estão presentes e a tarefa é somente documentação. O `scripts/verify.sh` existente ainda depende de manifests nos apps; a auditoria registra essa lacuna. Quando o baseline de código estiver completo, siga `ia/processo/PROTOCOLO-VERIFICACAO.md` e execute os níveis previstos, sem confundir uma definição de script com uma validação já realizada.
