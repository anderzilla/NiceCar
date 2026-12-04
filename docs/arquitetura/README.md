# Blueprint de arquitetura do NiceCar

**Status:** direção greenfield documentada; não é código nem implementação pronta.

## Ordem de leitura

1. [Visão do sistema](01-VISAO-DO-SISTEMA.md)
2. [Backend Python, SOLID e Clean Architecture](02-BACKEND-CLEAN-ARCHITECTURE.md)
3. [Plataformas web](03-PLATAFORMAS-WEB.md)
4. [Aplicativos móveis](04-APLICATIVOS-MOVEIS.md)
5. [Dados, integrações e segurança](05-DADOS-INTEGRACOES-E-SEGURANCA.md)
6. [Qualidade, estabilidade e operação](06-QUALIDADE-E-OPERACAO.md)
7. [Estrutura do monorepo](07-ESTRUTURA-DO-MONOREPO.md)
8. [ADRs e decisões técnicas](08-DECISOES-ARQUITETURAIS.md)

## Direção confirmada e proposta

- Backend central e jobs de negócio em Python; FastAPI permanece candidato até ADR.
- Web com Next.js/React e aplicativos com React Native.
- Uma API central modular atende todas as superfícies.
- Monorepo com aplicações e deployments separados por público.
- Backend começa como monólito modular; microserviços só com justificativa mensurável.
- Clean Architecture por domínio, dependências apontando para dentro.
- Contrato de API explícito; frontends não acessam persistência do backend.
- PostgreSQL transacional; integrações externas atrás de adapters; segurança, testes e operação desde a fundação.
- Next.js usa Node.js em desenvolvimento/build e pode exigir runtime de servidor na hospedagem. Não confundir isso com backend de negócio em Node; detalhes e opção estática estão na ADR-NC-004.

O demo deve ser revalidado e preservado. Tecnologias adicionais e decisões operacionais passam por ADR com evidências, equipe e compatibilidade. Clean Architecture não significa criar abstrações sem necessidade.
