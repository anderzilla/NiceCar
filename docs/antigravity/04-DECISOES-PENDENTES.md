# Registro de decisões pendentes para desenvolvimento

O agente pode pesquisar evidências e preparar recomendações; somente decisões já aprovadas podem virar regra vinculante. Atualize estado, responsável, data e impacto quando o proprietário decidir.

| ID | Decisão | Situação no contexto | Gate/impacto |
|---|---|---|---|
| DEC-01 | Escopo MVP inicial | Oficina de estética aparece como demo/MVP; ecossistema completo é objetivo final | confirma a primeira fatia, sem reduzir escopo final |
| DEC-02 | Localização exata e estado do demo | Workspace relata demo básica; auditoria GitHub encontrou scaffold | AG-00 bloqueia substituição/reaproveitamento até comparar |
| DEC-03 | Conta do consumidor | Conta global multiestabelecimento é proposta; contexto MVP também usa cliente por oficina | impacta identidade, deduplicação, consentimento e histórico |
| DEC-04 | Tenant e unidade | OficinaId é regra do MVP; empresa, marca, filial e franquia não estão fechadas para o produto completo | bloqueia schema multiempresa definitivo |
| DEC-05 | Planos, preços e impostos SaaS | plano base + módulos; permanência anual, ajuste grátis e R$1.500 foram ideias preliminares | bloquear checkout real até política aprovada |
| DEC-06 | Trial, inadimplência, downgrade, cancelamento e pró-rata | estados e prazos não definidos | bloqueia automatização de assinatura |
| DEC-07 | Contratação dos dez segmentos | lista estratégica existe; priorização e disponibilidade não aprovadas | construir catálogo configurável, lançar por onda |
| DEC-08 | PSP e monetização marketplace | taxa, comissão e provedor não definidos; no demo o pagamento é mock e oficina recebe direto | bloqueia pagamento real/payout |
| DEC-09 | KYC, reservas, chargeback e prazo payout | política operacional/regulatória não definida | bloqueia liquidação do marketplace |
| DEC-10 | Pagamento de assinatura SaaS | separado do serviço automotivo; PSP e cobrança ainda a decidir | separação contábil obrigatória |
| DEC-11 | Privacidade e histórico veicular | relação e compartilhamento controlado propostos | bloqueia compartilhamento entre prestadores |
| DEC-12 | Domínio/white-label | slots básicos do demo definidos; domínio próprio e revenda pós-demo | domínio precisa validar DNS, TLS e suporte |
| DEC-13 | Unidades, franquias e marcas | suporte futuro proposto, consolidação não decidida | impacta acesso, relatório e entitlement |
| DEC-14 | Integrações fiscais, notificações e geolocalização | demo usa mocks para gateway/NF; provedores reais não escolhidos | produção depende de contratos e segredo seguro |
| DEC-15 | Responsabilidades LGPD | controlador, operador, retenção, hipóteses legais e prazos a validar | gate jurídico/privacidade antes de produção |
| DEC-16 | Segurança de veículos elétricos | exige protocolo e especialista | gate obrigatório antes do módulo EV |

## Procedimento

Para cada decisão: registrar pergunta exata, opções, recomendação e impacto técnico/comercial; obter resposta do proprietário; atualizar esta tabela e documentos afetados; só então mudar regras ou migrar dados. Decisão provisória deve ter prazo e fallback reversível.
