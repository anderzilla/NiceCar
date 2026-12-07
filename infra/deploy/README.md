# Infraestrutura de Deploy (IaC)

Esta pasta receberá a definição declarativa de ambientes (`staging` e `prod`) somente após a definição do provedor cloud, região, DNS, Secret Manager e hospedagem Next.js registrados na [ADR-005](../../docs/adr/ADR-005-hospedagem-web-e-decisoes-pendentes.md).

Nenhum recurso pago ou credencial cloud deve ser provisionado ou commitado aqui sem aprovação explícita.
