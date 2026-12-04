# Requisitos funcionais consolidados

**Estado:** requisitos derivados do contexto NiceCar; dependem de decomposição em tarefas de engenharia e aceite de produto.

## 1. Consumidor e garagem

- Criar conta de pessoa física e autenticar/recuperar acesso.
- Manter um ou mais veículos, ficha técnica, quilometragem, fotos, documentos e histórico.
- Associar veículo de terceiro mediante autorização e permitir revogação.
- Localizar serviços e prestadores por categoria, localização, disponibilidade e reputação.
- Abrir solicitação por categoria ou texto livre; triagem assistida pode pedir esclarecimentos, sem emitir diagnóstico definitivo.
- Comparar propostas, conversar, agendar, reagendar e cancelar conforme política.
- Acompanhar aprovações, status e histórico autorizado; avaliar prestador.
- Pessoa jurídica consumidora, frotas, transferência de veículo e marketplace completo são expansão além do roteiro da demo.

## 2. Oficina de estética — fluxo operacional da demo

1. Recepção localiza ou cadastra cliente e veículo.
2. Abre OS com cliente, veículo do mesmo cliente e ao menos um item de catálogo (RN-10).
3. Check-in exige oito fotos, quilometragem e combustível; avarias pré-existentes podem ser registradas com posição e foto (RN-12).
4. Sistema registra eventos imutáveis, autor e horário (RN-13/14); avaria nova/incidente notifica gestor (RN-15).
5. Lavador/técnico executa itens permitidos e informa observações e consumo.
6. Extra exige orçamento e decisão registrada. Enquanto pendente, OS aguarda aprovação e não pode finalizar (RN-16/17).
7. Finalização exige itens concluídos/cancelados e checklist de saída com fotos (RN-18).
8. Entrega registra retirante e assinatura; pendência financeira exige permissão específica (RN-20).
9. Finalizada gera conta a receber; pagamento registrado gera lançamento de caixa append-only (RN-60/63).
10. Estoque baixa por ficha técnica quando item conclui; ajuste de consumo fica vinculado e auditado (RN-50/54).
11. Portal mostra progresso detalhado, valores e dados pertencentes àquele cliente; incidentes só são visíveis quando o gestor permite (RN-40/42/43).

### Aprovações obrigatórias

- Diagnóstico/desmontagem pago, se houver, é orçamento separado e aprovado antes do procedimento.
- Reparo tem orçamento independente; recusa não apaga custo de diagnóstico previamente autorizado.
- Serviço extra requer nova aprovação explícita e rastreável.
- Aprovação verbal registrada pela recepção deve guardar evidência, autor e data/hora.
- O sistema não deve inferir consentimento a partir de silêncio, status ou pagamento parcial.

## 3. Prestador completo

- Cadastro da empresa e unidades, equipe, catálogo, serviços, disponibilidade e perfil público.
- Gerenciar agenda, recepção, checklists, OS, orçamento, execução, histórico, estoque e caixa.
- Controlar funcionários por papel, escopo de unidade e permissão.
- Consultar produtividade e relatórios operacionais; estimativas gerenciais não substituem contabilidade oficial.
- Pagamento de serviços diretamente ao estabelecimento é a premissa da demo.

## 4. Prestador independente / serviço rápido

A visão inclui guincho, socorro mecânico/elétrico, bateria, borracharia móvel, chaveiro e reparo em campo. Fluxo proposto: cadastro/verificação → disponibilidade e área → solicitação → aceite/recusa → despacho/localização → chegada → orçamento adicional autorizado → execução → pagamento → repasse → avaliação/contestação. Não se exige o sistema completo de OS de uma oficina. A jornada e a política de preço ainda precisam de validação e não são demonstradas pelo código.

## 5. Administração NiceCar

Gerenciar cadastro, verificação e estado de consumidor, oficinas, prestadores independentes e unidades; catálogo de categorias; planos, entitlements e cobrança; pagamentos, repasses e disputas; suporte, moderação e conteúdo; campanhas/parcerias; e indicadores agregados. Toda ação privilegiada é autorizada, justificada quando envolve suporte e auditável.

## 6. Requisitos transversais

- Isolamento por tenant em cada leitura e escrita (RN-83).
- RBAC aplicado no backend e no serializer de saída (RN-80 a 82).
- Valores monetários como Decimal e movimentações sem edição retroativa (RN-63/67).
- IDs idempotentes para cobrança, webhooks e operações que podem ser repetidas.
- Hora UTC persistida e apresentada em America/Sao_Paulo (RN-14).
- Logs e notificações não devem revelar dados de outro tenant.
- Histórico de OS, caixa, estoque e auditoria é append-only.
- Uploads validados, autorização verificada e acesso por URL controlada.
