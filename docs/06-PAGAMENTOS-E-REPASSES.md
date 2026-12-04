# Pagamentos, marketplace e repasses

## 1. Dois fluxos financeiros separados

### Assinatura SaaS
A empresa paga à NiceCar plano e módulos. Esse fluxo tem contrato, cobrança, nota/imposto, inadimplência, estorno e conciliação próprios. A forma/provedor final não está definida nesta auditoria.

### Serviço automotivo
- **Oficina completa na demo:** cliente paga diretamente à oficina. A aplicação registra recebimento e alimenta contas/caixa para controle gerencial; a NiceCar não processa nem retém esse valor.
- **Prestador independente no marketplace futuro:** cliente paga na plataforma; PSP autorizado processa e realiza divisão/liquidação conforme contrato. O ledger registra valores devidos, taxa, estornos e repasse. O modelo não está implementado nem aprovado comercialmente.
- **Gateway do roteiro da demo:** botão de pagamento é mock/simulação, nunca confirmação de pagamento real.

Não contabilizar valor do serviço como receita da plataforma. Receita SaaS, eventual comissão, taxa de PSP, saldo do prestador, reserva e chargeback são rubricas distintas.

## 2. Fluxo marketplace proposto

1. Criar intenção de pagamento associada a serviço, orçamento aprovado, moeda e prestador elegível.
2. Mostrar preço, taxa, política de cancelamento e eventual orçamento adicional antes da confirmação.
3. Solicitar cobrança ao PSP com chave de idempotência; persistir referência do PSP, sem dados de cartão.
4. Verificar autenticidade, assinatura, timestamp e idempotência do webhook; tratar duplicatas e eventos fora de ordem.
5. Registrar eventos imutáveis e conciliar estado interno com o PSP.
6. Após captura/condição contratual, reconhecer valores em ledger: bruto, taxa NiceCar, tarifa PSP, impostos/retenções, reembolsos/reservas e líquido do prestador.
7. Liberar payout segundo janela e critérios de risco; obter estado final do PSP e reconciliar extrato.
8. Em disputa/chargeback, congelar valor elegível e abrir caso auditável, com comunicação e evidências.

O PSP mantém a fonte de verdade de liquidação; o ledger mantém a fonte de verdade interna de obrigação e saldo. Não guardar PAN/CVV.

## 3. Controles obrigatórios antes do go-live

- KYC/KYB e elegibilidade de recebedores; titularidade da conta de payout.
- Política de preço e orçamento extra; aceite explícito do cliente.
- Cancelamento, no-show, reembolso, chargeback, fraude e SLA de suporte.
- Reconciliação diária, relatório de divergências e operação de correção append-only.
- Idempotência em cobrança, captura, estorno e payout; retries limitados e observáveis.
- Segregação de acesso, trilha de auditoria e dupla aprovação para ações financeiras sensíveis.
- Chaves de PSP apenas em secret manager/ambiente; nunca em docs, commits, logs ou apps cliente.
- Modelo contábil, fiscal, contratual e regulatório validado por responsáveis especializados antes de processar dinheiro.

## 4. Entidades conceituais futuras

`PaymentIntent`, `PaymentAttempt`, `ProviderTransaction`, `LedgerEntry`, `FeeRule`, `Refund`, `Dispute`, `Payout`, `ReconciliationBatch` e `WebhookReceipt`. As tabelas do financeiro da oficina listadas em `ia/contexto/05-modelo-dados.md` atendem outro propósito e não devem ser reutilizadas como ledger de marketplace sem análise.

## 5. Pontos em aberto

PSP e países/estados suportados; comissão fixa/percentual; momento de captura; agenda de payout; reserva; divisão de responsabilidade por tributos; fluxo para serviço parcialmente concluído; garantia; tratamento de gorjeta; taxa do clube; restituição de assinatura SaaS.
