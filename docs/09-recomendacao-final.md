# 09 · Recomendação final

## Resposta à pergunta motriz

Esse problema não deve ser resolvido apenas com inteligência artificial. Parte da triagem se beneficia de um LLM como apoio, desde que o servidor revise. As consultas, o encaminhamento e o tratamento de dados sensíveis são mais seguros com regras e sistemas. As decisões sobre nota, benefício e medida acadêmica não devem ser delegadas ao modelo nas condições atuais. Nenhuma funcionalidade foi classificada como "usar IA" sem revisão humana.

## Classificação por funcionalidade

Categorias: **IA** (usar IA), **IA+H** (usar IA com revisão humana), **SEM IA** (usar solução não baseada em IA), **NÃO** (não implementar nas condições atuais).

| Funcionalidade | Classificação | Justificativa |
| --- | --- | --- |
| Identificar o assunto da mensagem (categoria) | IA+H | Categoria correta em 75% a 79% das execuções dos prompts (18 a 19 de 24). As regras por palavras-chave chegam a 75% (9 de 12) nos mesmos casos, e o LLM se destaca nos casos de interpretação (M10, M09, M06). Os erros foram de categoria em casos ambíguos e de fronteira. Recomendação: regras para os casos claros, LLM para o resto, servidor revisa |
| Identificar urgência | IA+H | A v3 chegou a 83% (20 de 24), contra 67% da v1 e 67% das regras. Os erros restantes estão em M06 e M08, com gabarito discutível. Urgência errada atrasa o atendimento, por isso a revisão é necessária |
| Reconhecer dados pessoais e sensíveis | SEM IA | O LLM acertou 24 de 24 nas versões 2 e 3, mas esse reconhecimento precisa ocorrer antes de enviar o texto ao modelo. Usar o modelo para achar dado sensível exige enviar o dado. Regras (CPF, matrícula, e-mail, termos de saúde e renda) cobrem o caso e preservam a minimização. As regras do teste acertaram 11 de 12 |
| Encaminhar ao setor responsável | SEM IA | Depende da categoria já definida. Uma tabela categoria para setor resolve com explicação total |
| Informar datas do calendário acadêmico | SEM IA | M08: a data precisa vir do calendário oficial, e o modelo não é fonte. Regras acertaram 4 de 4 |
| Informar situação de pagamento ou matrícula | SEM IA | Exige consulta autenticada ao sistema e confirmação de identidade. O modelo não tem o dado e pode inventar. Não foi testado com o modelo, por não ser adequado |
| Redigir rascunho de resposta | NÃO | Não foi testado neste projeto e é o ponto de maior risco de afirmar fatos sem base (R7). Pode ser reconsiderado com respostas-modelo aprovadas pela instituição e testes específicos |
| Enviar respostas simples automaticamente | NÃO | Mesmo respostas "simples" dependem de dados corretos e de classificação correta. Em 72 execuções houve erro de categoria, urgência ou encaminhamento em todas as versões. Sem revisão, esses erros chegariam ao estudante |
| Decidir revisão de nota | NÃO | Decisão de impacto direto. Em M04, a classificação de um pedido de revisão de nota variou com o prompt. Permanece com o servidor responsável. Revisão por pessoa é um direito do titular (art. 20) |
| Decidir benefício financeiro | NÃO | M05 envolve renda e vulnerabilidade, e a urgência só foi tratada corretamente após a regra explícita da v3. A decisão fica com a equipe responsável |
| Decidir medida acadêmica | NÃO | M10: o modelo variou a categoria entre versões (administrativo ou revisão de notas) e envolve dado de saúde. A decisão fica com a instância competente |

## Como cada versão do prompt sustenta as escolhas

- A v2 (definições) estabilizou a categoria e eliminou o gênero feminino inventado e o falso dado sensível. Foi mantida como base.
- A v3 (regras de encaminhamento) melhorou urgência e o caso de instrução embutida, mas perdeu encaminhamento em M09 e M12. Por isso o encaminhamento humano não deve depender só do modelo.
- Nenhuma versão acertou tudo, e três gabaritos (M08, M09, M12) são discutíveis. Isso reforça a classificação com revisão humana.

## Piloto de baixo risco

**Há um piloto justificável, e ele é de medição, não de operação:** a triagem (F1) em **modo sombra**. O modelo classifica as mensagens, mas o resultado não chega ao estudante nem altera a fila. O servidor triou como hoje, e o sistema compara as duas triagens. Os testes não justificam nada além disso: as taxas de acerto de 75% a 83% estão abaixo do que um uso operacional exigiria.

| Item | Proposta |
| --- | --- |
| Funcionalidade | Triagem de mensagens: categoria, urgência e sinal de revisão humana |
| Setor | Atendimento ou secretaria acadêmica, em categorias de menor risco: acesso ao AVA, calendário, documentos e pagamentos de rotina |
| Dados necessários | Só o texto da mensagem, após mascaramento de CPF, matrícula, e-mail, telefone e valores. Sem nome, histórico ou cadastro |
| Fora do piloto | Mensagens sobre revisão de nota, benefício, medida acadêmica e saúde. Elas vão direto à fila humana e nem chegam ao modelo |
| Limites de atuação | Nenhuma mensagem enviada ao estudante. Nenhuma mudança de fila ou prioridade. Nenhuma decisão. Duração de 4 semanas, com amostra mínima de 300 mensagens |
| Intervenção humana | Sempre: no modo sombra o servidor faz toda a triagem. Mensagens com instrução embutida, sem assunto ou com dado pessoal são marcadas para revisão por regra, independentemente do modelo |
| Critérios de qualidade | Concordância de categoria de pelo menos 90%. Concordância de urgência de pelo menos 85%. De todas as mensagens que o servidor marcar como de revisão obrigatória, o modelo deve sinalizar pelo menos 95%. Nenhuma informação inventada na justificativa. Nenhum dado pessoal nos logs |
| Interromper o piloto | Qualquer mensagem de categoria excluída enviada ao modelo. Qualquer dado pessoal não mascarado enviado ou registrado. Concordância de categoria abaixo de 80% por duas semanas seguidas. Duas falhas de encaminhamento humano em uma semana. Incidente de segurança |
| Condições mínimas para expandir | Metas atingidas por 4 semanas seguidas. Relatório de impacto elaborado. Parecer do encarregado. Contrato com o provedor. Canal de contestação funcionando. Plano de contingência testado. A primeira expansão é mostrar a sugestão ao servidor, com revisão de 100%. Envio automático ao estudante fica fora de qualquer fase deste plano |

Os limites numéricos são propostas minhas, não derivam de um cálculo estatístico. Com 12 casos e 2 repetições, não é possível estimar a taxa real de acerto, e a direção deve calibrá-los com o setor.

### Condições prévias ao piloto

1. Os controles de `docs/08` estão implementados e testados (mascaramento, regras de encaminhamento, logs, retenção).
2. Finalidade, base legal e provedor documentados e aprovados pelo encarregado.
3. A meta de 90% de categoria precisa ser realista: os prompts atuais ficaram em 75% a 79%. Antes do piloto, conferir os gabaritos discutíveis e melhorar os prompts em ambiente de teste.

## O que a direção pode decidir com esta análise

| Decisão | Itens |
| --- | --- |
| **O que testar** | Triagem em modo sombra (F1), após os controles de `docs/08`. Rascunho de resposta, só com respostas-modelo aprovadas |
| **O que modificar** | Revisar os gabaritos de M08, M09 e M12. Adicionar regras de encaminhamento fora do modelo. Ampliar os casos com escrita informal e menores de idade |
| **O que manter sob responsabilidade humana** | Revisão de nota, benefício financeiro, medida acadêmica, resposta ao estudante e a decisão final de qualquer triagem |
| **O que não implementar** | Decisão por IA em nota, benefício e medida acadêmica. Envio automático de respostas. Informar datas a partir do modelo |
| **O que resolver sem IA** | Reconhecimento de dados sensíveis, encaminhamento ao setor, consulta ao calendário, situação de pagamento e matrícula |

## Limites desta análise

1. Doze mensagens fictícias, duas repetições, um modelo e parâmetros padrão. Os resultados descrevem o experimento, não o desempenho com mensagens reais.
2. Viés entre grupos de estudantes e variação de escrita não foram medidos.
3. O rascunho de resposta, a consulta a sistemas e o envio automático não foram testados.
4. Os limites do piloto são propostas a calibrar.
5. As referências legais devem ser validadas pelo encarregado e pelo jurídico.
