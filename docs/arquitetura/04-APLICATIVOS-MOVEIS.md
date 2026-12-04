# Aplicativos móveis

## Direção proposta

React Native com Expo para Android e iOS, após validar câmera, localização, notificações, deep links, upload e distribuição. A documentação do React Native recomenda um framework para novos apps e aponta Expo como opção production-grade; escolha a SDK estável compatível no início do desenvolvimento.

## App consumidor

Conta, garagem, descoberta, solicitações, conversa, aprovação, status, histórico autorizado e notificações. Pedir localização no contexto necessário, explicar finalidade e permitir recusa quando o fluxo permitir.

## App de operação

Fila, agenda, check-in/out, fotos, etapas de execução, extras, evidências e despacho quando habilitado. Perfis de oficina e prestadores rápidos compartilham componentes só quando a jornada coincide. Separar bundle, identidade, publicação e capacidades reduz risco e permite evolução independente.

## Offline e sincronização

- Definir suporte offline por fluxo; começar com leitura cacheada mínima e rascunhos marcados.
- Dinheiro, aprovação, estoque e mudança de estado não fingem sucesso offline.
- Sync exige idempotency key, versão do recurso, conflito explícito, retry e expiração.
- Guardar o mínimo de PII local; proteger storage, remover no logout/expiração.
- Fotos usam fila privada com checksum, retry e estado visível.

## Release e validação

Bundle IDs e signing separados; ambientes dev/staging/prod; builds reproduzíveis; inventário de permissões/SDKs. Testar OS suportados, rede lenta, permissão negada, câmera interrompida, app encerrado e upload retomado. Coletar crash/analytics com minimização; nunca emitir placa, documento, mensagem ou token.

Se requisito nativo não funcionar com Expo managed/prebuild, registrar ADR comparando Expo/prebuild e React Native bare antes de scaffolding.
