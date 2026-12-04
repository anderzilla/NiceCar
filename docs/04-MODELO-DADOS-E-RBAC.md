# Arquitetura e modelo de dados conceitual

Este documento separa o mapa lógico especificado para a demo da arquitetura multiempresa mais ampla. Os nomes abaixo são conceitos/referências do contexto; não afirmam que tabelas estejam implementadas.

## 1. Limites de domínio

### Núcleo demo: oficina de estética
Identidade da oficina, usuários/perfis/permissões, clientes PF/PJ e subusuários, veículos, catálogo e ficha técnica, OS e itens, checklists/fotos/avarias, extras/eventos, agenda, logística, estoque, contas a receber/pagar, caixa, sócios, funcionários/comissões, notificações e auditoria. Veja `ia/contexto/05-modelo-dados.md`.

### Ecossistema futuro
Adicionar associações de consumidor a múltiplas empresas, convites e consentimentos por veículo/estabelecimento, prestador independente e despacho, assinatura/plano/módulo e ledger de marketplace. Separar esses domínios de OS e pagamentos da oficina. Não compartilhar automaticamente o histórico entre empresas.

## 2. Entidades de referência

| Domínio | Entidades do contexto | Invariantes |
|---|---|---|
| Tenant e acesso | Oficina, usuário, perfil, permissão, vínculo usuário-perfil, refresh token, auditoria | toda consulta escopa `oficinaId`; papéis têm mínimo privilégio |
| Cliente e veículo | Cliente PF/PJ, subusuário PJ, endereço, veículo | documento e placa únicos por oficina; veículo com OS é inativado, não apagado |
| Serviço | Categoria, serviço, ficha técnica, produto | preço da OS é snapshot; consumo sai por movimento |
| OS | Ordem, item, checklist, foto, avaria, evento, extra, logística | transições no backend; eventos append-only; extra aprovado explicitamente |
| Operação | Agenda slot, agendamento, fornecedor, estoque, inventário | slot sem dupla reserva; saldo calculado por movimentos |
| Financeiro | Conta receber/pagar, recebimento, pagamento, caixa, sócio, distribuição | Decimal; caixa append-only; estorno por lançamento inverso |
| Pessoas | Funcionário, regra/comissão, folha e itens | comissão vinculada ao item e devida quando OS paga |
| Marca | Rascunho/publicada, histórico, tokens compilados | só dono publica; versões restauráveis; contraste mínimo |

Para o futuro multiestabelecimento: `ConsumerAccount`, `Provider`, `ProviderLocation`, `CustomerRelationship`, `VehicleAccessGrant`, `Subscription`, `Entitlement`, `ServiceRequest`, `Quote`, `Appointment`, `EmergencyJob`, `PaymentIntent`, `LedgerEntry`, `Payout` e `ConsentRecord` são propostas, não tabelas existentes.

## 3. Regras arquiteturais propostas

- Um tenant representa uma oficina/empresa contratante; unidade/filial é escopo interno subordinado quando suportado.
- Conta de consumidor pode se relacionar a vários prestadores, mas cada relacionamento declara origem, finalidade, escopo e estado.
- Dados de cliente/veículo não são visíveis entre oficinas sem autorização legal e técnica explícita.
- Cada pedido, agendamento, atendimento emergencial, orçamento e OS é objeto distinto, com ciclo de vida próprio.
- Módulos habilitam capacidades por tenant; RBAC e entitlement são verificações cumulativas no servidor.
- Começar com modularidade interna e contratos claros; microserviços dependem de necessidade mensurável.
- Desativar módulo preserva histórico e segue regra de exportação/retenção; cancelamento não apaga dados imediatamente.
- Dinheiro em Decimal; tempo em UTC; ações críticas idempotentes e auditáveis.
- Segregação entre armazenamento transacional, arquivos, eventos e ledger deve ser definida antes do schema físico.

## 4. Matriz de autorização de funcionários

A matriz completa está em `ia/contexto/04-rbac.md`; permissões executáveis previstas em `packages/shared/rbac/RBAC_PERMISSIONS.json` (arquivo não encontrado no repositório auditado).

| Perfil | Acesso esperado |
|---|---|
| DONO | Administração da própria oficina; financeiro e configuração; curinga somente neste papel |
| GESTOR | Operação e equipe; sem alterar propriedade/assinatura da plataforma |
| RECEPCAO | Clientes, agenda, check-in, OS e recebimento restrito; sem execução técnica |
| LAVADOR | Fila de lavagem/higienização; executar item, comentar e solicitar extra; sem valores |
| TECNICO | Fila técnica por categoria, executar, comentar e solicitar extra; sem valores |
| SOCIO | Leitura do dashboard financeiro/DRE conforme escopo; sem gestão operacional |
| CLIENTE_PF | Portal: seus veículos/OS, aprovações e pagamentos |
| CLIENTE_PJ | Portal: frota e usuários sob gestão da empresa |
| CLIENTE_PJ_USUARIO | Apenas veículos e ações explicitamente liberados pela matriz |

Acesso de suporte interno NiceCar exige identidade segregada, MFA, escopo, motivo e prazo; não herda papel DONO.

## 5. Aplicação da autorização

1. Autenticação e associação ativa.
2. Checagem de perfil, permissão e escopo de unidade.
3. Checagem de tenant/relacionamento do recurso.
4. Checagem de entitlement para capacidade contratada.
5. Serialização remove campos vedados (RN-82); ocultar botão não protege API.
6. Auditoria de mutação e leitura sensível (RN-80/81).

Endpoints novos exigem caso autorizado e negado; repositórios novos, teste de isolamento de tenant.
