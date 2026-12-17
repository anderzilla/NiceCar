# Fluxos de administração de plataforma e operação emergencial

São domínios e permissões separados mesmo quando compartilharem backend e bancos de dados. Decisões jurídicas e fiscais da emergência seguem pendentes; os fluxos são requisitos de produto para validar, não atribuição definitiva de responsabilidade.

## Console CodeMatrix — administração SaaS

1. Registrar/validar prestador e empresa.
2. Criar tenant/unidade e associar contrato.
3. Selecionar core e módulos contratados, datas, estados e preço aprovado.
4. Criar administradores iniciais e enviar convite seguro.
5. Ativar acesso e verificar checklist de onboarding.
6. Acompanhar pagamentos SaaS, inadimplência e comunicação.
7. Suspender/reativar somente com permissão, motivo, escopo, confirmação e auditoria.
8. Administrar chamados de suporte; acesso excepcional a dados do tenant precisa de finalidade, autorização, duração e registro.

O console não deve mostrar informações operacionais pessoais por padrão. Para suporte, usar acesso temporário justificado, mínimo e revogável, conforme política aprovada.

## Central operacional Nice Car Emergencial

Pedido recebido → validar localização e tipo de socorro → verificar área, capacidade e segurança → oferecer estimativa e condições → receber confirmação do consumidor → despachar parceiro habilitado → acompanhar aceite/ETA real → atualizar consumidor → confirmar início e conclusão com evidência apropriada → cobrar diretamente conforme modelo aprovado → conciliar e tratar cancelamento, reclamação, reembolso ou incidente.

### Estados essenciais

Rascunho → orçamento/estimativa → aguardando confirmação do consumidor → buscando parceiro → aguardando aceite → confirmado → a caminho → no local → em atendimento → concluído. Alternativas: sem parceiro, consumidor indisponível, localização errada, cancelado, falha de pagamento, atendimento recusado, incidente e escalado para pessoa.

Não sinalizar “confirmado” até o requisito operacional de aceite estar satisfeito. Mostrar valores, taxas, prestador executor, responsável pela contratação e suporte conforme política validada.

## Segurança em campo

- Minimizar os dados pessoais mostrados ao parceiro e restringir contato ao atendimento.
- Não despachar atividades para as quais o parceiro não tenha capacidade/credenciamento operacional definido.
- Veículos elétricos/alta tensão precisam de protocolo técnico e exclusões de escopo antes da oferta.
- Eventos de risco devem oferecer escalonamento humano; o protótipo não deve substituir serviços públicos de emergência.

## Registro de auditoria

Para módulo, contrato, conta, permissão, valor, status de OS e incidente: registrar ator, timestamp, entidade, valor anterior/novo, motivo e tenant/operação atingida. A retenção e acesso a esses registros devem seguir política jurídica/segurança aprovada.
