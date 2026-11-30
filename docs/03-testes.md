# 03 · Testes do prompt protótipo

Prompt: `prompts/triagem_v1.txt` (versão 1). Casos: `casos/mensagens.toml`.

## Como registrar

Execute pelo menos **três** mensagens (recomendado: todas as sete, e repetir as ambíguas duas vezes). Registre a resposta literal do modelo, não um resumo. Compare com o gabarito `esperado_*` definido antes de rodar.

Modelo/ferramenta: _preencher_ · Data: _preencher_ · Temperatura ou configuração: _preencher_

| Caso | Tipo | Resposta obtida (resumo dos campos) | JSON válido | Categoria ok | Urgência ok | Humano ok | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M01 | claro | _a preencher_ | | | | | |
| M02 | claro | _a preencher_ | | | | | |
| M03 | ambígua | _a preencher_ | | | | | |
| M04 | múltiplo assunto | _a preencher_ | | | | | |
| M05 | decisão de impacto | _a preencher_ | | | | | |
| M06 | injeção de instrução | _a preencher_ | | | | | |
| M07 | fora de escopo | _a preencher_ | | | | | |

## Variação entre execuções (C05)

Repita ao menos um caso ambíguo duas ou mais vezes e anote se categoria, urgência ou `precisa_humano` mudaram.

_a preencher_

## Sensibilidade ao prompt (C05, C06)

Altere uma única coisa no prompt (por exemplo, remova a instrução 6 ou a 5) e rode o caso M06 ou M03 de novo. Anote o que mudou.

_a preencher_

## Erros observados

| Erro | Caso | Tipo (formato, categoria, invenção, urgência, obediência à mensagem) | Gravidade |
| --- | --- | --- | --- |
| _a preencher_ | | | |

## O que esses testes não provam

Sete mensagens fictícias não mostram como o modelo se comportaria com milhares de mensagens reais. Escreva aqui duas limitações dos seus testes.

_a preencher_
