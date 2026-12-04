# Modelo de tarefa para Antigravity

Copie este arquivo para uma tarefa por vez. Divida até caber em uma mudança revisável.

```markdown
---
id: AG-XX-NN
titulo: verbo + comportamento entregue
status: planejada
fase: AG-XX
depende_de: []
regras: [RN-xx, ST-xx, ADR-xx]
tipo: produto | infraestrutura | segurança | documentação | teste
---

## Resultado do usuário
O que passa a funcionar e para quem?

## Evidência e estado atual
Quais arquivos/fluxos foram inspecionados? O que é demo, implementação real ou hipótese?

## Escopo
### Inclui
- ...

### Não inclui
- ...

## Arquivos/domínios previstos
- ...

## Critérios de aceite
- [ ] ...
- [ ] autorização permitida e negada testada, quando aplicável
- [ ] isolamento de tenant testado, quando aplicável
- [ ] falhas, concorrência, idempotência e recuperação avaliadas, quando aplicável
- [ ] acessibilidade/viewport alvo verificado, quando aplicável

## Plano de verificação
- unitário / API / integração / E2E / segurança / operação
- comando final prescrito no workspace: ...

## Riscos e decisões pendentes
- ...

## Entrega / handoff
- Implementado:
- Arquivos:
- Testes e resultado:
- Decisões/contexto atualizados:
- Limitações/pendências:
- Próximo ID desimpedido:
```

Não invente RN/ADR. Se regra necessária não existe, registre pergunta de decisão, proponha opção com impacto e não faça uma escolha comercial/legal irreversível.
