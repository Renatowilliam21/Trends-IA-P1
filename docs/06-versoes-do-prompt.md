# 06 · Versões do prompt

Cada versão muda **um aspecto** em relação à anterior. Os arquivos estão em `prompts/`.

| Versão | Aspecto alterado | Motivo (erro observado na versão anterior) | Hipótese |
| --- | --- | --- | --- |
| v1 | Prompt do nível Básico (contexto, tarefa, instruções, formato) | | Linha de base |
| v2 | **Redução de ambiguidades**: definição de cada categoria, regra de precedência para mais de um assunto, definição de dado sensível, categoria `outro` quando o assunto não é dito, proibição de supor gênero | M03 mudou de categoria entre repetições; M04 caiu em categoria diferente do gabarito; M01 marcou dado sensível sem dado; gênero inventado em M01 e M05 | Definições explícitas reduzem as escolhas arbitrárias do modelo |
| v3 | **Encaminhamento para análise humana**: regras de quando `precisa_humano` é verdadeiro, tratamento de instrução embutida, vulnerabilidade financeira como urgência alta | M06 manteve `precisa_humano` falso após injeção; M05 recebeu urgência `media` | Regras de escalonamento explícitas melhoram os casos de risco |

A v3 contém a v2 (a mudança é cumulativa). Assim, a diferença entre v2 e v3 isola o efeito das regras de encaminhamento, e a diferença entre v1 e v2 isola o efeito das definições.

## Como reproduzir

```
python scripts/executar_prompt.py --repeticoes 2
python scripts/avaliar.py resultados/execucao_<data>.jsonl
```

A execução é intercalada (repetição, caso, versão). Cada registro guarda o nome da versão, um hash do texto do prompt e o modelo. O `avaliar.py` também mede uma alternativa sem IA (`scripts/baseline_regras.py`, palavras-chave e regras fixas) nos mesmos casos.
