# Blueprint de arquitetura do NiceCar

**Status:** proposta de arquitetura greenfield para revisão; não é implementação nem decisão irrevogável de stack.

## Ordem de leitura

1. [Visão do sistema](01-VISAO-DO-SISTEMA.md)
2. [Backend, SOLID e Clean Architecture](02-BACKEND-CLEAN-ARCHITECTURE.md)
3. [Plataformas web](03-PLATAFORMAS-WEB.md)
4. [Aplicativos móveis](04-APLICATIVOS-MOVEIS.md)
5. [Dados, integrações e segurança](05-DADOS-INTEGRACOES-E-SEGURANCA.md)
6. [Qualidade, estabilidade e operação](06-QUALIDADE-E-OPERACAO.md)
7. [Estrutura do monorepo](07-ESTRUTURA-DO-MONOREPO.md)
8. [ADRs e decisões pendentes](08-DECISOES-ARQUITETURAIS.md)

## Direção proposta

- Monorepo com aplicações e deployments independentes por público.
- Backend começa como monólito modular; microserviços só com justificativa mensurável.
- Clean Architecture por domínio, dependências apontando para dentro.
- Web consumidor, prestador e admin separadas; apps móveis consumidor e prestador separados.
- API com contrato explícito; frontends não importam domínio ou persistência do backend.
- PostgreSQL transacional; integrações externas atrás de adapters; segurança, testes, auditoria e operação desde a fundação.

Tecnologias são propostas iniciais sujeitas a ADR após revalidar demo, workspace, equipe e compatibilidade. Não fixe versões aqui. Clean Architecture não significa criar camadas ou abstrações sem necessidade.
