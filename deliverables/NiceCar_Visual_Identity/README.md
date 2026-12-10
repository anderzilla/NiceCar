# Nice Car — Identidade visual e experiência

Este pacote documenta a direção visual atual e define a base para protótipos de produto antes do desenvolvimento. Ele reúne a identidade de marca, tokens, princípios de interface, fluxos, estados críticos, ativos visuais e o protótipo navegável em HTML.

## Estado

- **Blue Performance** é a direção inicial preferida por refletir a preferência pela paleta azul da BMW; ainda precisa de aprovação formal como identidade definitiva.
- **Rosso Corsa** e **Satin Atelier** permanecem alternativas exploratórias.
- A estética esportiva usa fotografia de veículos fictícios, superfícies grafite com textura fosca inspirada em couro e costura vermelha apenas como detalhe decorativo.
- O Figma foi criado no espaço Apptiva a pedido do usuário. Acesse em [Nice Car — Identidade Visual e Protótipo Inicial](https://www.figma.com/design/2010PpcddbwtgWAhqXJIk1).
- O arquivo Figma está estruturado em três páginas por limite do plano Starter. A página de produto agrupa prestador, CodeMatrix, emergência e fluxos em boards distintos.
- O protótipo Figma contém telas editáveis e fluxos representados, mas ainda não tem transições clicáveis conectadas.
- O protótipo HTML é conceitual, não é implementação funcional e não define decisões jurídicas, comerciais ou de produção.

## Arquivos

| Caminho | Conteúdo |
|---|---|
| `index.html` | Comparador interativo de três direções e cinco superfícies |
| `hero-blue.png`, `hero-rosso.png`, `hero-satin.png` | Fotografias conceituais originais por direção |
| `brand/` | Estratégia de marca, assinatura e linguagem |
| `design-system/` | Fundamentos, tokens, componentes e acessibilidade |
| `product/` | Mapa de experiência, fluxos, responsabilidades e estados |
| `prototype/` | Escopo do protótipo, Figma e validação |
| `assets/logo/` | Assinaturas vetoriais originais da Nice Car |

## Plataformas cobertas

1. Site público para consumidores.
2. Aplicativo do consumidor.
3. Site comercial para aquisição de prestadores.
4. Painel web autenticado do prestador.
5. Aplicativo operacional do prestador.
6. Console administrativo da CodeMatrix, separado das experiências de negócio.
7. Console de despacho da operação emergencial Nice Car, sujeito à validação operacional e societária.

As seis primeiras refletem a estrutura de produto discutida; o console de despacho é uma necessidade operacional a validar, sem confundir a operação emergencial com a administração do SaaS.

## Premissas e decisões abertas

- O núcleo de gestão atende negócios automotivos de vários segmentos; os dez módulos especializados configuram capacidades verticais. O catálogo final dos módulos ainda precisa ser fechado.
- Consumidor e veículo têm identidade global na plataforma, mas atendimento, ordens, documentos comerciais e finanças pertencem ao prestador/tenant que os gerou.
- Compartilhamento entre prestadores exige finalidade clara, transparência, escopo mínimo e controles de acesso; cadastro global não significa acesso irrestrito.
- A Nice Car Emergencial é tratada como fluxo e operação separados, com cobrança direta ao consumidor conforme premissa anterior. O papel jurídico/fiscal e o responsável contratual/faturador ainda são bloqueadores para produção.
- A simulação comercial anterior de aproximadamente R$ 250,00 por mês mais R$ 50,00 por módulo é hipótese para estudo, não preço aprovado ou previsão de receita.
- O planejamento acordado é avançar pelo Plano 2 para lançamento inicial fechado, cobrindo desde já os controles do Plano 1; preparar o Plano 3 após o live test/lançamento fechado.

## Como revisar

1. Confirmar direção visual, marca e linguagem.
2. Validar os fluxos descritos em `product/` com prestadores, consumidores e operação de campo.
3. Resolver bloqueadores jurídicos, LGPD, tributários, PSP, preços, emergência e segurança veicular antes de congelar contratos e telas de produção.
4. Só então converter os protótipos aprovados em especificações de implementação.

Consulte `prototype/figma-link.md` e `prototype/prototype-scope.md` para entender o arquivo Figma e seus limites.

Para a jornada consumidor completa, consulte `product/consumer-full-journey.md` — da descoberta no site à garagem/histórico, incluindo busca por mapa, reputação, chat, orçamento, acompanhamento, aceite e avaliação. O diagrama editável está em `product/consumer-journey-flow.mmd`; `product/consumer-journey-flow-instructions.md` explica como abri-lo e modificá-lo no Mermaid Live Editor.
