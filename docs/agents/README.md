# Agentes de trabalho do NiceCar

Este diretório reúne perfis especializados para usar no Antigravity. São instruções operacionais para agentes, não código de aplicação nem uma afirmação de que agentes autônomos já foram instalados/configurados na ferramenta.

## Stack e fronteiras

- Backend central: Python, com uma única API modular para web, mobile e consoles.
- Web: Next.js com React.
- Mobile: React Native.
- FastAPI é framework candidato para o backend, sujeito à validação em ADR antes do scaffold.
- NestJS não é o backend do NiceCar. Next.js é o framework web e não deve concentrar regras de negócio, pagamentos ou autorização.
- Next.js exige Node.js para desenvolvimento e build; certos modos de hospedagem também usam runtime de servidor. Esse uso é da plataforma web, não uma API de negócio em Node. Ver ADR-NC-004.

## Como usar os agentes

1. O agente orquestrador lê os documentos de docs/ e confirma tarefa, evidências, dependências e estado do repositório.
2. Para cada tarefa, ativa apenas os especialistas necessários. Não executar todos em paralelo sem fronteiras claras.
3. Produto confirma regras e critérios; arquitetura define limites; UX valida a jornada antes da implementação visual.
4. Desenvolvimento entrega uma fatia vertical pequena. QA, segurança e UX revisam de forma independente quando aplicável.
5. O agente documental atualiza os registros afetados. O orquestrador revisa o diff e o handoff.
6. O proprietário aprova decisões comerciais, legais, de marca e mudanças irreversíveis. Agentes não inventam políticas em aberto.

## Papéis preparados

| ID | Papel | Quando chamar |
|---|---|---|
| AG-NC-00 | Orquestração e entrega | Sempre; planeja tarefa, coordena especialistas e fecha o handoff |
| AG-NC-01 | Produto e análise de negócio | Fluxos, requisitos, regras, critérios e questões pendentes |
| AG-NC-02 | Arquitetura Python e Clean Architecture | Bounded contexts, contratos, dependências e ADRs |
| AG-NC-03 | Backend Python | Casos de uso, API, persistência, integrações e testes do backend |
| AG-NC-04 | Web Next.js/React | Interfaces web e integração com a API Python |
| AG-NC-05 | Mobile React Native | Experiências de consumidor e prestador em celular |
| AG-NC-06 | UX research, fluxo e conteúdo | Jornada, linguagem, protótipos, redução de esforço e validação com usuários |
| AG-NC-07 | UI visual e acessibilidade | Sistema visual automotivo, responsividade, contraste e uso em contexto real |
| AG-NC-08 | QA e estratégia de testes | Testes de regra, contrato, integração, E2E e regressão |
| AG-NC-09 | Segurança, privacidade e LGPD | Threat modeling, tenant/RBAC, pagamentos, dados e controles |
| AG-NC-10 | Documentação técnica e produto | Documentos vivos, decisões, runbooks e ajuda contextual |
| AG-NC-11 | Plataforma, DevOps e confiabilidade | CI, ambientes, observabilidade, backup, deploy e recuperação |
| AG-NC-12 | Revisão independente | Revisão de código, UX, segurança e aderência ao aceite |

## Ordem de participação típica

Descoberta: AG-NC-01 + AG-NC-06 → desenho: AG-NC-02 + AG-NC-07 → implementação: AG-NC-03/04/05 → validação: AG-NC-08 + AG-NC-09 + AG-NC-06 → registro: AG-NC-10 → operação quando aplicável: AG-NC-11 → fechamento: AG-NC-00 + AG-NC-12.

Leia os prompts por papel em PROMPTS-POR-PAPEL.md e os princípios de UX em UX-PRINCIPIOS.md. Todo agente segue o prompt mestre do Antigravity, requisitos e decisões aprovadas.
