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

## F2 · (preencher) funcionalidade resolvível de forma mais simples

Sugestões para considerar: consulta ao calendário acadêmico, informar data de prova ou prazo, encaminhamento por categoria já escolhida, segunda via de documento.

## F3 · (preencher) funcionalidade com decisão de impacto

Sugestões para considerar: apoio à revisão de notas, concessão de benefício financeiro, medida acadêmica.

---

Ao final, indique em uma frase para cada funcionalidade a conclusão preliminar: usar LLM, usar alternativa simples, usar LLM com revisão humana ou não delegar à IA.
