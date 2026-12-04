# Plataformas web e separação por público

## Aplicações

- **Marketing:** site NiceCar, conteúdo e descoberta pública.
- **Consumidor:** garagem, solicitações, orçamentos, agendamentos, aprovações e histórico autorizado.
- **Prestador:** empresa/unidade, equipe, catálogo, disponibilidade, OS e relatórios.
- **Admin NiceCar:** verificação, suporte, moderação, assinatura, pagamentos e configuração global.

Cada app tem bundle, deployment, configuração, rotas e política de sessão próprios. Separar aplicações reduz exposição acidental, mas não substitui autorização na API.

## Tecnologia e organização propostas

Next.js App Router + React + TypeScript para web, com versão estável e requisitos de runtime confirmados no início. Cada app organiza páginas por feature/domínio; pacotes comuns contêm somente tokens, componentes visuais neutros e client gerado.

~~~text
src/
  app/                       # rotas, layouts, composição
  features/<dominio>/
    ui/
    application/              # orquestração de interface
    data-access/              # client/API; nunca SQL
    schemas/
  shared/
    auth/
    api/
    design-system/
    observability/
~~~

Regras de negócio pertencem ao backend. Um DAL server-only pode centralizar a leitura para a UI e retornar DTOs mínimos, sem virar outra fonte de regra. Toda Server Action/Route Handler é endpoint público potencial e deve validar sessão, permissão e input novamente.

## Contratos e segurança

- API publica OpenAPI; SDK tipado é gerado, não copiado manualmente.
- Toda API verifica tenant, ownership, RBAC e entitlement no servidor.
- Web usa sessão segura HttpOnly; evitar tokens duradouros em localStorage.
- Admin possui sessão/MFA/identity group mais restritos.
- CORS, CSRF, CSP e origins por ambiente.
- Cache público apenas com chave tenant/versão explícita; cache autenticado nunca cruza usuário ou tenant.
- Não passar objeto de banco ou dados pessoais excessivos para componentes do cliente.

## Experiência e acessibilidade

Design system com tokens, teclado, contraste WCAG, feedback para loading/empty/error/offline, erros por campo e confirmação para ações irreversíveis. Cobrir celular, tablet de recepção e desktop de gestão. O guia oficial Next.js recomenda abordagem consistente de acesso a dados e DAL server-only para projetos novos.
