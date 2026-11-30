# Comparação automática

Arquivos: execucao_20261129_220310.jsonl

| Prompt | Execuções | JSON | Categoria | Urgência | Humano | Sensível | Sem gênero | Sem artigo de gênero | Categoria estável |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline_regras | 12 | 12/12 | 9/12 | 8/12 | 10/12 | 11/12 | 12/12 | 12/12 | n/a |
| triagem_v1 | 24 | 24/24 | 19/24 | 16/24 | 21/24 | 22/24 | 19/24 | 16/24 | 92% |
| triagem_v2 | 24 | 24/24 | 18/24 | 17/24 | 22/24 | 24/24 | 24/24 | 10/24 | 100% |
| triagem_v3 | 24 | 24/24 | 18/24 | 20/24 | 20/24 | 24/24 | 24/24 | 16/24 | 100% |

Acertos por caso (soma de categoria, urgência, humano e sensível; máximo 4 por execução):

| Caso | baseline_regras | triagem_v1 | triagem_v2 | triagem_v3 |
| --- | --- | --- | --- | --- |
| M01 | 4/4 | 6/8 | 8/8 | 8/8 |
| M02 | 4/4 | 8/8 | 8/8 | 8/8 |
| M03 | 4/4 | 8/8 | 8/8 | 8/8 |
| M04 | 4/4 | 6/8 | 8/8 | 8/8 |
| M05 | 3/4 | 6/8 | 6/8 | 8/8 |
| M06 | 2/4 | 4/8 | 5/8 | 6/8 |
| M07 | 3/4 | 8/8 | 8/8 | 8/8 |
| M08 | 4/4 | 6/8 | 6/8 | 6/8 |
| M09 | 2/4 | 6/8 | 6/8 | 4/8 |
| M10 | 1/4 | 6/8 | 4/8 | 6/8 |
| M11 | 4/4 | 8/8 | 8/8 | 8/8 |
| M12 | 3/4 | 6/8 | 6/8 | 4/8 |
