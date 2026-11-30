# 02 · Funcionalidades analisadas

Escolha no mínimo três e responda as sete perguntas para cada uma. Devem aparecer:

1. uma funcionalidade aparentemente adequada a LLM;
2. uma que possa ser resolvida de forma mais simples;
3. uma que envolva decisão de impacto relevante para o estudante.

As perguntas são: entrada, resultado esperado, adequação de LLM, erros possíveis, impacto dos erros, alternativa mais simples, necessidade de revisão humana.

Escreva com suas palavras. A estrutura abaixo vem com um exemplo de preenchimento só para a primeira, para mostrar o nível de detalhe esperado.

---

## F1 · Triagem de mensagens (adequada a LLM)

| Pergunta | Resposta |
| --- | --- |
| Entrada | Texto livre da mensagem do estudante, sem identificação real |
| Resultado esperado | Categoria, urgência, setor sugerido, indicação de dado sensível e se precisa de humano |
| LLM é adequado? | Em boa parte sim: texto livre, vocabulário variado, erros de escrita, mensagens com mais de um assunto |
| Erros possíveis | Categoria errada em mensagem ambígua; subestimar urgência; inventar informação ausente; obedecer instrução escrita dentro da mensagem; respostas diferentes para o mesmo texto |
| Impacto dos erros | Médio: atraso no atendimento e encaminhamento ao setor errado; alto se uma mensagem urgente for classificada como rotina |
| Alternativa mais simples | Formulário com assunto obrigatório e palavras-chave. Resolve os casos claros, falha nos ambíguos |
| Revisão humana | Sim para urgência alta, ambiguidade e baixa confiança. Amostragem periódica nos demais |

## F2 · Informar datas e prazos do calendário acadêmico (resolvível de forma mais simples)

| Pergunta | Resposta |
| --- | --- |
| Entrada | Pergunta do estudante sobre uma data ou prazo (início de semestre, trancamento, prova, matrícula) |
| Resultado esperado | A data oficial correta, com a fonte |
| LLM é adequado? | Não como fonte da informação. O modelo entende a pergunta, mas pode "lembrar" uma data errada ou de outro ano. O dado vem do calendário oficial |
| Erros possíveis | Informar data inventada ou desatualizada; confundir semestres, cursos ou campi; responder com segurança sem base oficial |
| Impacto dos erros | Alto para o estudante que perde um prazo por confiar na resposta; baixo para o volume de atendimento |
| Alternativa mais simples | Página de calendário pesquisável, respostas prontas por assunto e busca por palavra-chave que devolve o texto oficial. Se houver geração, só a partir do trecho oficial recuperado |
| Revisão humana | Não para respostas copiadas do calendário oficial. Sim quando a pergunta fugir do calendário ou envolver exceção |

## F3 · Apoio à decisão sobre revisão de notas e benefício financeiro (decisão de impacto)

| Pergunta | Resposta |
| --- | --- |
| Entrada | Pedido do estudante, histórico acadêmico e financeiro, normas da instituição |
| Resultado esperado | Recomendação ou decisão sobre deferir ou indeferir a revisão ou o benefício |
| LLM é adequado? | Não para decidir. Pode, no máximo, resumir o pedido e listar as normas aplicáveis para quem decide |
| Erros possíveis | Aplicar regra errada ou inexistente; tratar casos parecidos de forma diferente; viés contra perfis de estudantes; justificativa convincente porém incorreta; vazar dados financeiros e de notas |
| Impacto dos erros | Alto: reprovação ou aprovação indevida, perda de benefício, tratamento injusto, risco de LGPD e de contestação formal |
| Alternativa mais simples | Fluxo de formulário com critérios objetivos das normas, checklist para o servidor responsável e prazos controlados por sistema |
| Revisão humana | Obrigatória. A decisão e a motivação ficam com pessoa responsável, com direito de recurso do estudante |

---

## Conclusão preliminar por funcionalidade

| Funcionalidade | Conclusão preliminar |
| --- | --- |
| F1 Triagem de mensagens | Usar LLM como apoio, com revisão humana nos casos de urgência alta, ambiguidade e decisão. A confirmar nos testes |
| F2 Calendário acadêmico | Usar alternativa simples (consulta ao calendário oficial). LLM só para reescrever o trecho oficial, se necessário |
| F3 Revisão de notas e benefícios | Não delegar a decisão à IA. Apoio restrito a resumo para o servidor responsável |
