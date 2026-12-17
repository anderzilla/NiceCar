# Fundamentos do sistema visual

## Direção visual de trabalho

Blue Performance é a direção preferida para aprofundar, sem declarar seleção final. Rosso Corsa e Satin Atelier ficam documentadas como opções. Cada tema altera cores, hero e detalhes; as diferenças entre consumidor e prestador são estabelecidas também por densidade, hierarquia e tarefas, não apenas pela cor.

## Paletas atuais

| Tema | Base escura | Cor principal | Cor secundária | Fundo claro |
|---|---|---|---|---|
| Blue Performance | `#0B1A2B` | `#1673ED` | `#56C8EF` | `#F3F5F7` |
| Rosso Corsa | `#181411` | `#E43A2E` | `#E9BD59` | `#F5F1E9` |
| Satin Atelier | `#172127` | `#3E6971` | `#AEBCC2` | `#F1F3F3` |

Tokens completos em `tokens.json`. Costura atual: `#B94147`, somente como ornamento sutil. Não assumir que a cor de costura é uma cor semântica de estado.

## Tipografia

O protótipo HTML usa Arial/Helvetica como fallback universal. Para especificação Figma, começar por Inter ou uma sans-serif de alta legibilidade e confirmar licenças e renderização multiplataforma. Rampa de referência: display 48/52, H1 36/42, H2 28/34, H3 20/28, corpo 16/24, apoio 14/20, legenda 12/16. Interfaces mobile não devem cair abaixo de 14 px em texto essencial.

## Forma e acabamento

- Raio funcional pequeno e consistente, superfícies simples e espaçamento amplo.
- Grafite/couro: textura fosca de baixa frequência e contraste, em áreas escuras de apoio.
- Pesponto vermelho: uma linha curta, pontilhada ou tracejada em bordas selecionadas. Não contornar todos os componentes.
- Fotografia de carro serve à narrativa e não pode comprometer leitura de texto ou acessibilidade.
- Aplicar overlay escuro em texto sobre foto; validar contraste com a imagem mais clara do recorte.

## Diferenças por produto

- **Consumidor:** descoberta, confiança e ações rápidas; espaços claros, fotografia e leitura simples.
- **Prestador web:** gestão diária; navegação persistente, listas, filtros e estados operacionais.
- **App prestador:** executar tarefas em movimento; controles grandes, poucas opções por tela e rascunho/offline claro.
- **Console CodeMatrix:** identidade visual mais neutra; forte contexto administrativo, auditoria e confirmação de ações de alcance amplo.
- **Console emergencial:** visão de despacho, localização e escalonamento; evidenciar explicitamente que pertence à operação emergencial Nice Car.

## Estrutura recomendada do Figma

Separar páginas por propósito: `00 Marca & Tokens`, `01 Consumidor`, `02 Prestador`, `03 CodeMatrix`, `04 Operação Emergencial`, `05 Fluxos & Estados`. Usar nomes de camadas legíveis, componentes reutilizáveis e frames em dimensões de tela reais. Valores são orientativos até teste com usuários.
