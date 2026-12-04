# Administração, segurança e LGPD

## 1. Console interno NiceCar

Separar contas internas das contas dos tenants. Capacidades previstas: gestão de consumidor, prestadores, empresas/unidades, verificação e suspensão; catálogo de serviços e segmentos; plano, assinatura e entitlements; pagamento, repasse e disputa; campanha, conteúdo e parceria; suporte, moderação; métricas agregadas; configuração e estado operacional.

### Acesso privilegiado

- MFA obrigatório; SSO/identidade corporativa quando disponível.
- Papéis distintos (suporte, risco, financeiro, moderação, operações, plataforma).
- Privilégio mínimo e escopo por ação; proibir conta compartilhada.
- Acesso a dados de tenant em suporte com motivo, ticket, escopo e expiração; aprovação adicional para dado sensível/financeiro.
- Auditoria resistente a alteração, revisão periódica de acessos e alertas para exportação/acesso em massa.
- Ações de suspensão, reembolso, payout e alteração de contrato com confirmação, idempotência e eventual dupla aprovação.

## 2. Segurança técnica

Requisitos derivados das RN-80 a RN-83 e ADRs:

- Isolamento tenant obrigatório em consulta e mutação; teste cruzado negativo.
- RBAC no servidor, escopo de unidade, serializer de valores e revisão de autorização objeto a objeto.
- Autenticação segura, rotação/revogação de sessão, proteção contra força bruta, recuperação e verificação de conta.
- Segredos fora do Git; rotação e menor privilégio. Dados reais não vão para agentes externos.
- TLS, criptografia de armazenamento conforme classificação, backups cifrados e restauração exercitada.
- Upload de imagem/documento com limite, validação MIME/conteúdo, antivírus quando aplicável, URL assinada e expiração.
- Webhooks assinados, replay/idempotência e segregação por provedor.
- Limite de taxa, validação de entradas, proteção contra enumeração e monitoramento de eventos.
- Logs sem tokens, credenciais, CPF/CNPJ completo ou conteúdo pessoal desnecessário.
- Dependências e build com revisão, atualização e artefatos rastreáveis.

## 3. Inventário e ciclo de dados pessoais (a construir)

| Dado/atividade | Finalidade inicial | Controles a definir |
|---|---|---|
| Conta, contato e documento | autenticação, relacionamento e cobrança | minimização, validação, acesso e retenção |
| Veículo, placa, chassi, quilometragem | identificação, serviço e histórico autorizado | escopo por relação, mascaramento, correção e exportação |
| Fotos e documentos | evidência de entrada/serviço/saída | consentimento/informação, acesso, prazo e descarte |
| Localização de serviço rápido | despacho e segurança operacional | coleta durante serviço, granularidade e retenção curta |
| Mensagens, aprovações e avaliações | execução e resolução de disputa | retenção definida, moderação e direito de contestação |
| Pagamento e payout | cobrança, conciliação e obrigações | minimização; cartão somente no PSP |
| Auditoria e segurança | proteção, investigação e obrigação | acesso restrito, integridade e retenção justificada |

## 4. Governança LGPD — pendências antes de produção

- Identificar controlador(es), operadores, subprocessadores e responsabilidades entre plataforma e prestadores.
- Registrar finalidade e hipótese legal por tratamento; consentimento quando aplicável, separado por finalidade e revogável.
- Publicar avisos de privacidade claros e canais para titular.
- Implementar consulta, acesso, correção, portabilidade quando aplicável, oposição, revogação e exclusão/anonimização conforme base e obrigações de retenção.
- Definir retenção por categoria e ciclo de expurgo, incluindo backups, arquivos, mensagens e contas encerradas.
- Avaliar compartilhamento de histórico veicular; não revelar relações de outro prestador por padrão.
- Avaliar dados de localização e imagens, incidentes de segurança e relatório de impacto quando necessário.
- Contratos de operador/suboperador, transferência internacional e política de resposta a incidente.
- Nomear contato/encarregado conforme aplicabilidade e validar o plano com assessoria jurídica/privacidade brasileira.

Este documento não declara conformidade legal; enumera desenho e decisões necessárias.
