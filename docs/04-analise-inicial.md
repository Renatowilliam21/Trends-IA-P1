# 04 · Análise inicial

Objetivo: mostrar que a decisão sobre usar IA depende da natureza e do risco de cada funcionalidade.

## Quadro-síntese

| Funcionalidade | Natureza principal | LLM? | Revisão humana | Conclusão preliminar | Evidência usada |
| --- | --- | --- | --- | --- | --- |
| F1 Triagem de mensagens | L | Sim, como apoio | Em urgência alta, ambiguidade e decisão | Usar como apoio com revisão humana; os testes confirmam o uso parcial | docs/03-testes.md, casos M01 a M07 |
| F2 Calendário acadêmico | C | Não como fonte | Só fora do calendário | Alternativa simples; LLM só reescreve texto oficial | análise em docs/02 |
| F3 Revisão de notas e benefícios | D + R | Não para decidir | Obrigatória | Não delegar a decisão | análise em docs/02 |

## Parágrafo de conclusão (máx. 10 linhas)

Responda: o que os testes mostraram sobre os limites do modelo? Por que a mesma tecnologia leva a recomendações diferentes em F1, F2 e F3? O que falta investigar nos próximos níveis?

Nos testes da triagem (14 execuções), o modelo produziu JSON válido em todas e acertou os casos claros. Falhou em pontos que importam: a categoria mudou entre repetições na mensagem ambígua, a urgência de um pedido de apoio financeiro ficou abaixo do esperado e, diante de uma instrução embutida na mensagem, o modelo a ignorou mas não encaminhou o caso à equipe. Também inventou o gênero do estudante. Isso sustenta usar o LLM como apoio à triagem, nunca como decisor, e sempre com revisão humana em urgência, ambiguidade e decisão. A funcionalidade F2 depende de dado oficial e se resolve com consulta ao calendário. A F3 envolve decisão de alto impacto e não deve ser delegada. Para o nível Intermediário falta testar variações do prompt, definir critérios de qualidade e comparar com uma alternativa por regras.
