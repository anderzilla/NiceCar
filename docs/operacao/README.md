# Documentação de Operação — Índice

Esta pasta concentra guias operacionais, runbooks, políticas de backup/restauração, observabilidade e procedimentos da operação SaaS e da operação emergencial da Nice Car.

## Documentos de referência atuais
- [Mapa de ambientes (dev, homologação, produção)](../arquitetura/09-MAPA-APLICACOES-DOMINIOS-E-AMBIENTES.md#6-mapa-de-ambientes)
- [Limites do Console CodeMatrix e API](../seguranca/01-LIMITES-CONSOLE-E-API.md)
- [Qualidade e operação](../arquitetura/06-QUALIDADE-E-OPERACAO.md)
- [Administração, segurança e LGPD](../07-ADMIN-SEGURANCA-E-LGPD.md)
- [Setup de acessos e ambiente](../setup/02-ACESSOS-E-AMBIENTE.md)

## Princípios operacionais
- **Separação financeira e operacional:** SaaS CodeMatrix, Emergencial Nice Car e operação direta dos prestadores possuem livros financeiros, suporte e métricas distintos.
- **Nenhum dado real em ambiente local:** desenvolvimento usa PostgreSQL local em container e integrações em modo Mock.
- **Runbooks pendentes para antes de produção:** backup/restore ensaiado, resposta a incidentes, rotação de segredos, escalonamento de emergência e SLAs/RPO/RTO.
