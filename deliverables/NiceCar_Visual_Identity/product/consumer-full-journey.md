# Jornada completa do consumidor — descoberta, contratação e histórico

## Objetivo

Permitir que uma pessoa descubra e escolha um prestador com confiança, registre pessoa/veículo/endereço sem dificuldade, converse, acompanhe o serviço, tome decisões explícitas sobre orçamento e conclusão, avalie o atendimento e consulte o histórico futuro. Site e app compartilham a mesma jornada e conta; o app prioriza uso recorrente e notificações, enquanto o site deve permitir descobrir a rede antes de exigir cadastro sempre que a ação não precise de autenticação.

## Princípios de produto

- **Descobrir antes de pedir dados:** permitir explorar categorias, região, perfis e reputação sem obrigar a criar conta no primeiro clique. Solicitar conta ao salvar, conversar ou abrir pedido.
- **Uma jornada, vários canais:** a solicitação, mensagens, aprovações e status aparecem sincronizados no site/app, com notificações conforme preferências e permissões.
- **Lista e mapa juntos:** lista acessível é a forma principal de comparar; mapa ajuda a entender a região e nunca é a única maneira de selecionar.
- **Decisão documentada:** orçamento, mudanças de escopo e aceite/rejeição final sempre têm ação explícita e registro com data/hora.
- **Responsáveis visíveis:** antes de contratar, mostrar quem executará, quem cobrará, condições, forma de contato e suporte.
- **Histórico pertence ao consumidor:** a pessoa vê seus atendimentos e documentos, mas nenhum prestador recebe o histórico de outro prestador por causa da identidade global.

## Fluxo macro

```mermaid
flowchart TD
 A[Site público: conhecer e explorar] --> B[Escolher categoria e região]
 B --> C[Resultados em lista e mapa]
 C --> D[Comparar perfil, reputação, distância e disponibilidade]
 D --> E[Ver perfil do prestador]
 E --> F{Quer tirar dúvida?}
 F -->|Sim| G[Entrar/criar conta e iniciar mensagem/chat]
 F -->|Não| H[Iniciar pedido ou agendamento]
 G --> H
 H --> I{Conta e veículo completos?}
 I -->|Não| J[Cadastrar pessoa, veículo e endereço]
 I -->|Sim| K[Revisar pedido]
 J --> K
 K --> L[Enviar solicitação; aguardar aceite do prestador]
 L --> M[Receber diagnóstico/orçamento]
 M --> N{Decisão do consumidor}
 N -->|Aprovar| O[Prestador inicia/continua o serviço]
 N -->|Pedir ajuste| P[Conversa e novo orçamento]
 P --> M
 N -->|Recusar/cancelar| Q[Registrar decisão e orientar próximos passos]
 O --> R[Acompanhar etapas e mensagens]
 R --> S[Alerta de serviço pronto]
 S --> T[Revisar serviço, valores, evidências e documentos]
 T --> U{Aceitar conclusão?}
 U -->|Sim| V[Finalizar, pagar/confirmar conforme regra aprovada]
 U -->|Não / problema| W[Reportar divergência e falar com prestador/suporte]
 W --> R
 V --> X[Avaliar serviço e prestador]
 X --> Y[Histórico da garagem: todos os serviços]
 Q --> Y
```

## Etapas e conteúdo por tela

### 1. Entrada pelo site ou app

**Site público:** marca e promessa em linguagem simples; campo de categoria/necessidade; cidade, CEP ou localização aproximada; botões “Encontrar prestador” e “Pedir socorro”; explicação curta da rede e como funcionam avaliações.

**App:** início com busca, botão de socorro, garagem, atendimentos em aberto e histórico. Pessoa sem sessão pode explorar; ao iniciar uma ação que exige identidade, explicar por que o cadastro é necessário e salvar o contexto para retomar depois.

Na primeira visita, oferecer três caminhos claros: **Entrar**, **Criar conta** ou **Explorar sem conta**. Quem cria conta desde o início pode preencher perfil, veículo e endereço e depois buscar; endereço/veículo podem ser concluídos progressivamente quando a pessoa ainda está apenas explorando. Quem explora como visitante encontra categorias e prestadores e só precisa entrar/criar conta quando for conversar ou enviar o pedido. Em ambos os caminhos, manter categoria, região e prestador já escolhidos ao solicitar o cadastro.

**Estados:** site/app indisponível, sem resultados ainda, localização negada, sem internet, usuário já tem conta, link de convite ou campanha.

### 2. Cadastro e identidade

1. Escolher criar conta ou entrar.
2. Informar celular/e-mail e confirmar código.
3. Informar nome e dados essenciais para identificar e contatar.
4. Explicar que o perfil de consumidor é global dentro da rede Nice Car.
5. Separar os dados necessários para a conta/pedido de compartilhamentos opcionais entre prestadores.
6. Mostrar destinatários, finalidade e escopo antes de cada compartilhamento.
7. Salvar preferências de notificação por canal e finalidade, sem assumir opt-in universal.

**Recuperação:** código vencido, telefone/e-mail incorreto, conta existente, duplicidade, mudança de contato e solicitação de recuperação. Não apagar formulário nem contexto da busca por falha de código.

### 3. Cadastro de veículo / garagem

Fluxo: “Adicionar veículo” → placa ou cadastro manual → confirmar dados encontrados (tipo, marca, modelo, ano/versão quando disponíveis) → apelido opcional (ex.: Carro da família) → indicar veículo principal opcional → revisar privacidade e salvar.

- Não exigir VIN/chassi sem necessidade demonstrada.
- Se consulta de placa falhar, permitir concluir manualmente.
- Mostrar placa parcialmente protegida em telas públicas.
- Evitar duplicar por placa; permitir corrigir dados incorretos.
- Informar que dados técnicos do veículo podem ser enviados ao prestador escolhido apenas para o atendimento autorizado.
- Veículo elétrico/híbrido pode ser identificado para adequar capacidade do prestador; exibir alerta de segurança e restrição apenas com regra operacional definida.

### 4. Endereços

Permitir salvar casa, trabalho e outros endereços frequentes, com apelido opcional. Campos: CEP, rua, número, complemento, bairro, cidade/UF e referência opcional. O usuário confirma o pin no mapa ou corrige digitando endereço. Informar qual endereço será usado no atendimento e quem poderá vê-lo.

Endereço de residência não deve ser exposto no mapa público do prestador. Endereço exato só é entregue a quem precisa executá-lo, no momento apropriado, e conforme consentimento/base legal e política aprovados. Para serviços em local, oferecer opção de buscar apenas por região sem compartilhar o ponto exato.

### 5. Busca, categoria, região e mapa

1. Perguntar “Que serviço você procura?” e oferecer busca por palavras simples, categoria e “Não sei, me ajude”.
2. Pedir região/CEP/endereço ou localização do aparelho naquele momento, explicando finalidade.
3. Exibir resultados sincronizados em **lista e mapa**. A lista é o modo padrão e acessível; mapa tem pinos numerados que correspondem aos cartões.
4. Filtrar por categoria/tipo de atendimento, região/raio, disponibilidade/horário, atendimento móvel/local, faixa de preço publicada e reputação. Mostrar filtros ativos e ação “Limpar filtros”.
5. Ordenar por distância, melhor avaliação, disponibilidade ou preço apenas se esses dados estiverem confiáveis e comparáveis; explicar critério e sinalizar conteúdo patrocinado.
6. Mostrar vazio com alternativas: ampliar região, remover filtro, alterar horário, pedir orçamento a mais de um prestador ou falar com suporte.

**Cartão de resultado:** nome/foto/identidade empresarial; categoria/serviços; distância aproximada e área atendida; distância e ETA só se confiáveis; nota média com número de avaliações e período; comentário recente útil; disponibilidade confirmada ou “consultar”; preço inicial/faixa somente se fornecido pelo prestador com condições; etiquetas de verificação apenas se existir verificação definida; botão “Ver perfil”.

**Mapa:** pinos não podem ocultar lista equivalente. Agrupamentos em áreas densas; alternativa textual e navegação por teclado; informar se o pin é endereço público comercial ou área aproximada. Não mostrar coordenadas privadas de oficinas domiciliares/parceiros de campo.

### 6. Perfil e comparação de prestadores

Exibir: nome comercial e responsável, descrição, categorias, endereço comercial ou área de atendimento, horários/agenda, serviços, condições e faixa de preço quando houver, métodos de contato, política de orçamento/cancelamento, avaliações e respostas, fotos autorizadas, dados de verificação com explicação, distância aproximada e ações.

**Reputação:** nota média + número de avaliações + data/recência; distribuição simples; relatos recentes; resposta do prestador. Mostrar só avaliações associadas a atendimento concluído conforme regras antifraude/moderação. Não transformar selo pago em “melhor avaliado” nem sugerir qualidade garantida.

### 7. Contato por mensagem ou chat

No site autenticado e app: iniciar conversa a partir do perfil ou de um pedido. Conversa em uma thread por solicitação, com histórico de mensagens e anexos autorizados; mostrar quem está respondendo; permitir enviar texto, foto/documento quando aplicável; indicar enviado/entregue/falhou; informar horário esperado de resposta apenas se suportado por dados reais. Notificar pelo app e pelos canais que o consumidor configurou.

- Se houver contato antes do pedido, pedir só os dados necessários e explicar que a conversa será registrada na plataforma.
- Se não houver conta, conduzir cadastro sem perder perfil/serviço escolhido.
- Oferecer bloquear/denunciar, ajuda e encerramento da conversa.
- Evitar publicar telefone/endereço residencial no perfil e nos resultados.
- Mensagens do consumidor sobre orçamento e aceite devem poder ser vinculadas à OS para não substituírem a ação formal de aprovar.

### 8. Criar solicitação/agendamento

Selecionar prestador/serviço → selecionar veículo → descrever necessidade com pergunta guiada e opção “não sei” → informar endereço de atendimento/entrega ou pedir orientação → escolher data/horário preferido → adicionar observação/foto opcional → revisar dados, compartilhamentos e condições → enviar.

Antes do envio, resumir: prestador executor, serviço/necessidade, veículo, endereço, horário, estimativa/condição de orçamento, taxa, regra de cancelamento, responsável por cobrança e canal de ajuda. Após envio, mostrar “Pedido enviado — aguardando resposta”, nunca “serviço confirmado” antes da aceitação do prestador.

### 9. Diagnóstico, orçamento e decisão

Notificar que existe orçamento. Na tela, separar mão de obra, peças, taxas, tributos se aplicável, total, validade, prazo estimado, condição de pagamento e o que não está incluído. Mostrar fotos/diagnóstico e diferenças em relação ao pedido original.

Ações explícitas: **Aprovar orçamento**, **Pedir esclarecimento/ajuste**, **Recusar orçamento**. A aprovação exige revisão do total e confirmação; registrar pessoa, data/hora e versão. Recusa permite motivo opcional, encerra ou devolve para ajuste conforme política. Trabalho fora do escopo aprovado requer orçamento adicional e nova aprovação. Não inferir aprovação pelo silêncio.

### 10. Acompanhamento durante a execução

Timeline com estados compreensíveis, prestador responsável e horário de cada atualização. Estados de referência: pedido recebido; prestador respondeu; veículo recebido/serviço agendado; diagnóstico; orçamento aguardando consumidor; aprovado; em execução; aguardando peça/cliente; serviço pronto; encerrado; cancelado.

Em qualquer fase, o consumidor pode abrir conversa, consultar resumo, pedir ajuda e ver mudanças de preço/prazo. Mensagens importantes ficam associadas ao pedido e notificações levam de volta à etapa certa.

### 11. Aviso de serviço pronto e aceite/recusa da conclusão

Notificação: “Seu veículo está pronto para retirada/entrega” ou texto específico. A tela de revisão apresenta serviços executados, peças, valor aprovado x valor final, diferença justificada, fotos/evidências se aplicável, observações, documentos/garantia quando aplicável, endereço/horário de retirada ou entrega e suporte.

O consumidor pode:

- **Confirmar que recebeu/conferiu o serviço** e seguir para pagamento/encerramento conforme política acordada.
- **Informar que não aceita a conclusão/relatar problema**, selecionar motivo, anexar evidência e iniciar conversa/contestação sem perder o histórico.
- **Pedir esclarecimento** antes de aceitar.

Não usar aceite genérico para renunciar a direitos legais. O que acontece com pagamento, retenção, garantia, reexecução, estorno ou disputa depende de contratos/PSP/política validada. Registrar status e não forçar avaliação positiva.

### 12. Pagamento e encerramento

Apresentar total final, descontos, taxas, crédito/estorno e recebedor. Distinguir “registrado”, “autorizado”, “pago” e “liquidado”. Deixar claro se o consumidor paga diretamente ao prestador ou à operação Nice Car. Oferecer apenas métodos confirmados para aquele prestador/fluxo.

Concluir atendimento com comprovante/recibo ou documento fiscal conforme responsável legal, resumo do serviço, peças, observações, garantia aplicável e canal de suporte. Se pagamento falhar, guardar atendimento e apresentar opções conforme regra comercial sem criar duplicidade de cobrança.

### 13. Avaliação e retorno

Após conclusão, pedir nota e comentário opcional separados por serviço, comunicação e experiência geral; permitir enviar depois ou pular. Explicar que avaliação pública ficará associada a atendimento válido, disponibilizar política de moderação e permitir editar/contestar conforme regras aprovadas. Não impedir acesso ao histórico se a pessoa não avaliar.

Com consentimento, oferecer salvar prestador/favorito e lembretes de manutenção configuráveis. Não inferir defeito ou criar recomendação comercial como diagnóstico técnico.

### 14. Histórico de todos os serviços

Na garagem/histórico, listar serviços do consumidor em todos os prestadores com filtros por veículo, período, categoria, prestador e estado. Cartão mostra data, prestador, veículo, tipo de serviço, valor/estado de pagamento e status final. Detalhe mantém linha do tempo, orçamento e versões aprovadas, mensagens, anexos, comprovante/documento, garantia/retorno, avaliação e link para suporte/recontato.

Permitir exportar/solicitar cópia dos dados e gerir acessos/compartilhamentos. Histórico consolidado é visível ao próprio consumidor; cada prestador vê seus próprios atendimentos, exceto dados específicos que o cliente compartilhe expressamente com outra finalidade autorizada.

## Modelo de navegação recomendado

### Site consumidor

Início · Categorias · Prestadores · Como funciona · Ajuda · Entrar/Minha conta. Busca por região no início, CTA emergencial sempre claro, perfis comparáveis, histórico acessível após login e conversas sob conta autenticada.

### App consumidor

Início · Buscar · Minha garagem · Atendimentos · Perfil/Privacidade. Badge textual para orçamento, mensagem e serviço pronto; tocar na notificação abre a tela correspondente. Socorro disponível em destaque, sem substituir ajuda de risco/serviços públicos.

## Bloqueadores e hipóteses a validar

- Se cadastro é obrigatório antes do pedido, da conversa ou apenas na aprovação; recomendação UX: permitir explorar antes e pedir cadastro progressivamente.
- Modelo de rating, verificação e moderação; evitar selos sem critérios publicados.
- Geocodificador/mapas, custo, cobertura, privacidade e granularidade de localização do prestador/consumidor.
- Política de mensagens, retenção de anexos, moderação, SLA e alertas push/e-mail/SMS.
- Definição de “aceite da conclusão” e impactos financeiros/garantia/disputa.
- Quem contrata e cobra cada serviço, PSP, documento fiscal, cancelamento e reembolso.
- Bases legais, controladores, consentimentos, retenção e direitos LGPD por finalidade.
- Catálogo final de categorias e vínculo com os dez módulos contratáveis.

## Critérios de aceite

1. Uma pessoa sem conta consegue localizar serviços por categoria e região e entender como abrir o mapa/lista.
2. A pessoa compara prestadores e interpreta nota e quantidade de avaliações sem confundir avaliação com garantia.
3. A pessoa cria conta e adiciona veículo/endereço; se localização ou busca por placa falhar, completa manualmente sem perder dados.
4. A pessoa consegue enviar mensagem pelo site/app e recuperar a thread junto ao pedido.
5. Antes de enviar pedido, consegue identificar prestador, veículo, local, horário, valor/condições, responsável e cancelamento.
6. A pessoa distingue pedido enviado, prestador aceitou, orçamento pendente e execução iniciada.
7. A aprovação, recusa ou pedido de ajuste do orçamento é uma ação explícita, versionada e recuperável.
8. O alerta de serviço pronto leva à revisão de escopo, preço e resultado antes de finalizar; problema abre ajuda/contestação.
9. Conclusão, pagamento, avaliação e documentos ficam disponíveis no histórico com filtros por veículo, data e prestador.
10. A pessoa vê seu histórico global sem liberar automaticamente atendimentos a cada prestador da rede.
