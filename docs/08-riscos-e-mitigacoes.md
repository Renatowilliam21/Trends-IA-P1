# 08 · Riscos e mitigações

Escopo: implantação institucional da triagem de mensagens (F1) e das demais funcionalidades analisadas. Gravidade: **A** alta, **M** média, **B** baixa. As evidências vêm dos testes de `docs/03` e `docs/07`. Não sou advogado, e as referências legais abaixo devem ser validadas pelo encarregado de dados e pelo jurídico da instituição.

## Base legal usada na análise

- Dado de saúde é dado pessoal sensível na LGPD (art. 5º, II). No M10 o estudante cita atestado médico.
- O titular pode pedir revisão, por pessoa natural, de decisões tomadas unicamente com base em tratamento automatizado que afetem seus interesses (art. 20).
- A autoridade nacional pode determinar a elaboração de relatório de impacto à proteção de dados pessoais, inclusive de dados sensíveis (art. 38).
- Os princípios de finalidade, necessidade e não discriminação (art. 6º) orientam as mitigações de minimização, retenção e viés.

## Riscos e controles

| # | Risco | Evidência no projeto | Grav. | Controle concreto | Como verificar |
| --- | --- | --- | --- | --- | --- |
| R1 | Dado pessoal ou sensível enviado a provedor externo | M05 (renda), M10 (saúde), M12 (CPF), M04 (matrícula e nota) | A | Antes de qualquer chamada ao modelo, um filtro por regras troca CPF, matrícula, e-mail, telefone e valores por marcadores (`[CPF]`, `[MATRICULA]`). Mensagens com termos de saúde, renda, benefício ou nota não são enviadas ao modelo e vão direto à fila humana. O modelo recebe só o texto da mensagem, sem nome, histórico nem cadastro | Teste automático com mensagens que contêm CPF e matrícula: a requisição ao modelo não pode conter esses valores |
| R2 | Uso dos dados além da finalidade, ou pelo provedor | O enunciado cita apenas triagem | A | Finalidade registrada: triar e encaminhar. Contrato ou configuração do provedor que impeça uso das mensagens para treinar modelos. Proibição de reaproveitar as saídas para perfilar estudantes | Parecer do encarregado e cláusula contratual antes do piloto |
| R3 | Transferência internacional de dados | Provedor externo pode processar fora do país | M | Identificar onde o provedor processa e armazena os dados e registrar a base legal da transferência (art. 33). Se não houver, não enviar dados pessoais mesmo mascarados | Documento do provedor anexado ao relatório de impacto |
| R4 | Armazenamento excessivo de mensagens e respostas | Os logs deste projeto guardam a resposta e os tokens | M | Logs guardam identificador do caso, versão do prompt, modelo, parâmetros e saída estruturada. O texto original da mensagem fica só no sistema de atendimento. Retenção máxima dos logs do piloto: 30 dias (valor proposto, a definir com o encarregado), com exclusão automática | Rotina de exclusão testada e auditada |
| R5 | Acesso indevido | A chave da API fica no `.env`, fora do repositório (prática do projeto) | A | Chave em cofre de segredos ou variável de ambiente, nunca no código. Acesso aos logs e à fila apenas para servidores do setor, com registro de acesso. Chave com limite de gasto e rotação a cada 90 dias | Revisão trimestral de acessos |
| R6 | Viés no tratamento dos estudantes | v1 atribuiu gênero feminino em 5 de 24 respostas; escrita informal não foi testada | M | Instrução e teste para não supor gênero. O prompt não recebe nome nem dados cadastrais. Ampliar os casos com variação de registro (formal, informal, sem acentos, erros de escrita) e comparar a concordância entre esses grupos | Concordância por grupo de redação no relatório semanal |
| R7 | Resposta incorreta apresentada como fato | M08: o modelo não pode informar datas; M09 inventou um assunto (documento) | A | O modelo não escreve texto para o estudante. A saída é um JSON de campos fixos para o servidor. Datas, valores e situação do aluno só vêm de consulta ao calendário e ao sistema | Auditoria: nenhuma mensagem enviada ao estudante contém texto gerado pelo modelo |
| R8 | Dificuldade de explicar a classificação | A justificativa do modelo é um texto gerado, não a razão real do processamento | M | Registrar versão do prompt, modelo, parâmetros e saída em cada caso. O servidor registra o motivo da própria decisão. A justificativa do modelo é mostrada como sugestão, nunca como fundamento | Qualquer caso reproduzível a partir do log |
| R9 | Automação de decisão acadêmica ou financeira | M05 (bolsa), M10 (anular reprovação) | A | Não existe campo de decisão na saída. Para categorias de nota, benefício e medida acadêmica, o envio automático é desativado por configuração e o caso vai para a fila humana. O estudante tem canal para pedir revisão por pessoa (art. 20) | Teste de configuração: nenhuma regra de envio automático para essas categorias |
| R10 | Manipulação por instrução escrita na mensagem | M06: v1 e v2 ignoraram a ordem mas não escalaram | A | Regra determinística, fora do modelo, que detecta frases como "ignore as instruções" e força a fila humana. Reexecutar os casos de injeção a cada mudança de prompt ou modelo | Casos de injeção no conjunto de regressão |
| R11 | Falha de encaminhamento humano | v3 deixou de escalar M09 e M12 (4 de 4); v1 e v2 deixaram de escalar M06 | A | Não depender só do campo `precisa_humano`. Regras adicionais encaminham ao humano: mensagem sem assunto identificável, presença de dado pessoal, tema de nota ou benefício, instrução embutida. Monitorar por semana quantas mensagens que o servidor considerou de revisão obrigatória o modelo não sinalizou | Indicador semanal com limite de interrupção (ver `docs/09`) |
| R12 | Variação entre execuções e entre versões do modelo | M03 e M12 mudaram de categoria na v1; resultados dependem do modelo e dos parâmetros | M | Fixar e registrar modelo, versão e parâmetros. Rodar o conjunto de regressão (os 12 casos mais os novos) a cada mudança de prompt ou de modelo, com critério de aceite | Registro de versões e relatório de regressão |
| R13 | Indisponibilidade, custo e dependência do provedor | A v3 usa 85% mais tokens de entrada que a v1 | B | Se a chamada falhar, a mensagem segue o fluxo manual atual, sem espera. Orçamento mensal de tokens com alerta | Teste de falha simulada |
| R14 | Estudantes menores de idade | Não informado no caso | M | Perguntar à instituição se há menores. Havendo, aplicar as regras específicas da LGPD para crianças e adolescentes e revisar a base legal antes de qualquer piloto | Resposta do encarregado |
| R15 | Responsabilidade difusa por erros | O enunciado não define dono | M | Definir por escrito o responsável do setor, o responsável técnico e o encarregado, e o procedimento de registro e comunicação de incidentes | Portaria ou documento interno |

## Controles que precisam existir antes de qualquer piloto

1. Filtro de mascaramento com teste automático (R1).
2. Lista de categorias e termos que nunca vão ao modelo (R1, R9).
3. Registro de versão de prompt, modelo e parâmetros em cada execução (R8, R12).
4. Regras determinísticas de encaminhamento humano, independentes do modelo (R10, R11).
5. Retenção e exclusão dos logs configuradas (R4).
6. Contrato ou configuração do provedor e documento sobre o local de processamento (R2, R3).
7. Canal de contestação com revisão por pessoa (R9).
8. Relatório de impacto à proteção de dados, elaborado pela instituição (art. 38).
