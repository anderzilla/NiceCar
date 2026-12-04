# AG-00 — revalidar demonstração e baseline

**Tipo:** leitura somente. **Não editar código.**  
**Objetivo:** localizar a demonstração básica citada pelo proprietário, identificar a cópia de código confiável e preparar as próximas tarefas sem perder nada.

## Prompt de execução

Inspecione o workspace aberto e o repositório acessível. Comece lendo `AGENTS.md` e `LEIA-ME.md`. Verifique caminhos, Git status/branch/remotes/head, arquivos não rastreados e estrutura de apps. Procure a demonstração e registre onde está, como é iniciada, stack visível, fluxos/telas e limites. Não presuma que o demo está em `main` ou que a estrutura de produção já existe.

Compare evidência do demo, documentos do produto e árvore Git. Não copie arquivos, instale dependências, rode migrações, altere código, mova pastas, apague, resete nem faça checkout. Não exponha valores de `.env`, tokens ou credenciais. Se só houver placeholders ou se duas cópias divergirem, identifique-as e explique qual evidência ainda falta.

Entregue:

1. Identidade do workspace e repositório, branch, HEAD e estado local.
2. Localização da demonstração; fluxos comprovados por inspeção visual/leitura e funcionalidades não demonstradas.
3. Inventário curto do código por app, API, dados, infraestrutura e testes.
4. Diferenças entre demo, contexto local e documentos `docs/`.
5. Lista de decisões/bloqueios que precisam de resposta humana.
6. Próxima sequência AG recomendada com dependências e riscos.

Salve o resultado em `docs/antigravity/STATUS-BASELINE.md` somente se o checkout e as permissões permitirem um arquivo de documentação. Não sobrescreva resultado existente; anexe data/hora ou proponha um novo nome. Não inclua segredos. Ao terminar, aguarde a confirmação do proprietário antes de iniciar alterações de código se o checkout estiver diferente do baseline GitHub ou tiver mudanças locais não entendidas.
