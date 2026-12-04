# Módulos, assinaturas e regras comerciais

## 1. Oferta em camadas

- **Consumidor PF:** gratuito no modelo inicial.
- **Oficina de estética — demo:** gestão SaaS com funcionalidades do escopo congelado; gateway de serviço é simulado.
- **Prestador completo — expansão:** plano base e capacidades adicionais por segmento, se aprovados.
- **Prestador independente — expansão:** jornada simplificada e remuneração transacional a definir.
- **Futuro:** clube de fidelidade, parcerias e benefícios; dependem de validação de economia unitária e termos.

## 2. Catálogo de segmentos considerados

| Segmento | Código sugerido | Situação |
|---|---|---|
| Lavacar | CAR_WASH | Compatível com demo/fluxos de estética; delimitar catálogo |
| Estética automotiva | AUTO_DETAILING | Foco confirmado do MVP |
| Martelinho de ouro | PAINTLESS_DENT | Expansão proposta |
| Autoelétrica | AUTO_ELECTRICAL | Expansão proposta |
| Mecânica nacional | DOMESTIC_MECHANICS | Expansão proposta |
| Mecânica de importados | IMPORTED_MECHANICS | Expansão proposta |
| Mecânica de elétricos | EV_MECHANICS | Expansão com análise de segurança |
| Borracharia | TIRE_SHOP | Expansão proposta; borracharia móvel também pode ser serviço rápido |
| Performance | PERFORMANCE | Expansão proposta |
| Mecânica de luxo | LUXURY_MECHANICS | Expansão proposta |

Os dez segmentos vieram do planejamento estratégico; somente estética está no escopo congelado da demo. A ordem de lançamento é recomendação a validar por demanda, capacidade e risco.

## 3. Entitlement e assinatura — desenho recomendado

Cada contrato deve registrar cliente, plano e versão comercial, módulos/capacidades, limites, preço, moeda, vigência, estado, origem, histórico e política de alteração. Estado de assinatura e entitlement são explícitos; evento do PSP não concede acesso sem validação. Entitlement central no servidor é cumulativo com RBAC.

Estados a definir e testar: proposta, trial, ativa, inadimplente/em tolerância, suspensa, cancelamento agendado, encerrada. Downgrade não apaga registros; definir acesso de leitura/exportação, vencimento e retenção contratual.

Dependências entre módulos devem ser descritas em catálogo versionado. Não cobrar duas vezes por um serviço comum do núcleo.

## 4. Termos já discutidos, ainda não aprovados como política final

- Permanência mínima de 12 meses para contrato base.
- Módulo adicionado/removido afetaria fatura seguinte, com permanência mínima de um mês por módulo.
- Um ajuste gratuito por módulo durante o contrato anual; alterações extras poderiam custar uma mensalidade do módulo.
- Personalização profissional de página estimada em R$ 1.500 ou mais.
- Independentes pagariam por transação; taxa, preço, cancelamento e payout ainda sem definição.
- Clube de fidelidade pago pelo consumidor e benefícios/preços especiais configurados por prestador.
- Preços são indicações preliminares; não constituem tabela aprovada.

Antes de cobrar, definir ciclo, pró-rata, impostos, reajuste, trial, inadimplência, tolerância, suspensão, cancelamento, reembolso e tratamento de disputas.

## 5. White-label

Na demo: slots limitados (cor, superfície, fonte, nome, logo), prévia dos quatro temas, validação de contraste, rascunho/publicação, restauração e dez versões, conforme RN-90 a 97. Domínio próprio, nível de revenda/parceiro e edição avançada são pós-demo. Não aceitar script/HTML arbitrário.
