# Checklist de aceite e conclusão

Use por tarefa, épico, fase e lançamento. Marque “não aplicável” com motivo; não marque sem evidência.

## Tarefa

- [ ] Escopo e estado inicial foram verificados.
- [ ] Critérios de aceite estão ligados a requisito/RN/ADR ou decisão registrada.
- [ ] Alteração pequena e revisável; sem arquivos não relacionados no diff.
- [ ] Demo e dados existentes preservados.
- [ ] API valida autorização no servidor; testa usuário autorizado e negado.
- [ ] Recurso multi-tenant testa leitura/escrita cruzada negativa.
- [ ] Dinheiro Decimal, snapshots e histórico imutável conforme regra.
- [ ] Erros, concorrência, retries e idempotência foram tratados quando aplicável.
- [ ] Testes automatizados e verificação final executados conforme processo local.
- [ ] Documentação/contexto e entrega da tarefa atualizados.
- [ ] Diff revisado para segredos, dados reais, migração, acessibilidade e impacto em outros apps.
- [ ] Nada foi commitado/pushed/deployado sem pedido.

## Fase / go-live

- [ ] Fluxos ponta a ponta aprovados por pessoa de produto/usuários-piloto.
- [ ] Privacidade, direitos do titular, retenção e subprocessadores revisados.
- [ ] Threat model e revisão de segurança em autenticação, tenant, RBAC, arquivos e pagamentos.
- [ ] Backup e restauração ensaiados; monitoramento, alertas e runbooks disponíveis.
- [ ] Provedores reais aprovados, contratos e secrets seguros; sandbox testado.
- [ ] Migração e rollback ensaiados; suporte e incidentes preparados.
- [ ] Pendências comerciais, fiscais, legais e de operação aprovadas.
- [ ] Critérios de escala, acessibilidade e localização cumpridos.
