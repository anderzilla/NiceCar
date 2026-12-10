# Fluxos do consumidor final

Projetados para baixa familiaridade digital: uma tarefa por etapa, linguagem simples, progresso visível, dados preservados e ajuda clara. Esta página resume os fluxos. A especificação completa, com todas as telas, estados, dados, mensagens, critérios de aceite e bloqueadores, está em [`consumer-full-journey.md`](consumer-full-journey.md).

## 1. Criar conta e controlar privacidade

```mermaid
flowchart LR
 A[Entrar ou criar conta] --> B[Informar telefone ou e-mail]
 B --> C[Confirmar código]
 C --> D[Adicionar dados essenciais]
 D --> E[Explicar cadastro e rede Nice Car]
 E --> F[Rever dados e finalidades]
 F --> G{Compartilhamento opcional?}
 G -->|Escolhe sim| H[Registrar escopo e finalidade]
 G -->|Agora não| I[Seguir com recursos que não dependem disso]
 H --> J[Resumo de privacidade]
 I --> J
 J --> K[Conta pronta]
```

**Exceções:** código expirado ou inválido, contato já cadastrado, tentativa suspeita, acessibilidade/assistência, edição e revogação. Não tratar consentimento amplo como condição obrigatória para função sem relação com esse compartilhamento.

## 2. Adicionar veículo

Garagem → adicionar veículo → buscar por placa ou preencher manualmente → revisar marca/modelo/ano → corrigir campos → definir nível e finalidade de compartilhamento → salvar. Se a consulta externa falhar, manter os dados já preenchidos e permitir cadastro manual. Alertar sobre possível duplicidade antes de criar outro veículo.

## 3. Encontrar e contratar serviço

Escolher veículo → escolher o que precisa (ou “não sei”) → confirmar localização/horário → comparar prestadores e condições → abrir detalhes → revisar preço/estimativa, taxas, prazo e responsável → confirmar solicitação/contratação → acompanhar status → aprovar alteração de orçamento se houver → concluir, avaliar ou pedir ajuda.

**Regras de compreensão:** explicar se é orçamento a aprovar ou preço fechado. Mostrar serviços disponíveis como cartões com nome e breve descrição; mapa é complementar à lista. Antes da confirmação, mostrar endereço, veículo, prestador, forma de pagamento e política de cancelamento.

## 4. Pedido emergencial

```mermaid
flowchart LR
 A[Início: Pedir socorro] --> B[Escolher problema ou Não sei]
 B --> C[Confirmar local ou digitar endereço]
 C --> D[Responder perguntas essenciais de segurança]
 D --> E[Ver responsável, estimativa, cobrança e condições]
 E --> F{Confirmar pedido?}
 F -->|Não| G[Editar ou sair sem cobrança de atendimento confirmado]
 F -->|Sim| H[Buscar parceiro — ainda não confirmado]
 H --> I{Parceiro aceita?}
 I -->|Não| J[Mostrar indisponibilidade e alternativas/ajuda]
 I -->|Sim| K[Confirmar atendimento e acompanhar]
 K --> L[Conclusão, comprovante e suporte]
```

O sistema deve indicar explicitamente se a operadora é a Nice Car e quem executará. Sem aceite do prestador de campo, não prometer atendimento confirmado nem horário garantido. Falhas de GPS, dados móveis, atraso, ausência, cancelamento, recusa, acidente ou divergência precisam de caminho de suporte.

## 5. Acompanhar atendimento

Resumo fixo com número de referência, serviço, veículo, empresa/responsável, valor e estado. Linha do tempo em texto (“Pedido recebido”, “Aguardando aprovação”, “Em atendimento”). Permitir consultar orçamento, anexos/evidências, conversa e suporte. Mudança de valor ou escopo exige nova revisão/aprovação registrada.
