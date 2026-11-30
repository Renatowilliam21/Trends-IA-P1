# P1 · Análise de viabilidade para um caso real

**Autor:** Renato William Rodrigues de Souza · Curso Trends IA
**Memorando técnico (artefato principal):** [MEMORANDO_TECNICO.md](MEMORANDO_TECNICO.md)
**Vídeo de apresentação:** _inserir o link do YouTube (não listado)_

## Resumo do caso

Uma instituição de educação digital recebe milhares de mensagens de estudantes (matrícula, documentos, pagamentos, calendário acadêmico, revisão de notas, acesso ao AVA, solicitações administrativas). A direção considera usar IA para classificar mensagens, identificar prioridade, encaminhar, redigir respostas, enviar respostas simples e apoiar decisões sobre revisão de notas, benefícios financeiros e medidas acadêmicas. As mensagens contêm dados pessoais, financeiros, de notas e acadêmicos.

## Objetivo

Responder, com evidências, à pergunta: **esse problema deveria realmente ser resolvido com inteligência artificial?** O projeto analisa cada funcionalidade, testa prompts protótipos com mensagens fictícias, define critérios de avaliação, identifica riscos com controles concretos e recomenda onde usar IA, onde exigir revisão humana, onde não usar IA e se há um piloto de baixo risco. Não há sistema final, banco de dados, interface nem integração.

## Recomendação em uma frase

Nenhuma funcionalidade deve usar IA sem revisão humana. A triagem pode ser testada como apoio em modo sombra, as consultas e o encaminhamento devem usar regras e sistemas, e as decisões sobre nota, benefício e medida acadêmica não devem ser delegadas ao modelo. Detalhes no [memorando](MEMORANDO_TECNICO.md).

## Entregas por nível

| Nível | Tag | Conteúdo |
| --- | --- | --- |
| Básico | `p1-basico` | Decomposição, três funcionalidades, prompt v1, 14 execuções |
| Intermediário | `p1-intermediario` | Critérios, 12 casos, prompts v2 e v3, comparação, 72 execuções |
| Avançado | `p1-avancado` | Riscos e controles, recomendação final, piloto, memorando |

## Estrutura dos arquivos

| Caminho | Conteúdo |
| --- | --- |
| `MEMORANDO_TECNICO.md` | Memorando técnico completo |
| `docs/01-decomposicao.md` | Proposta separada em atividades menores |
| `docs/02-funcionalidades.md` | Análise de três funcionalidades |
| `docs/03-testes.md` | Testes do prompt v1 (Básico) |
| `docs/04-analise-inicial.md` | Síntese do nível Básico |
| `docs/05-criterios.md` | Critérios de avaliação e 12 casos de teste |
| `docs/06-versoes-do-prompt.md` | Três versões do prompt e o motivo de cada mudança |
| `docs/07-resultados-intermediario.md` | Comparação das versões e conclusões |
| `docs/08-riscos-e-mitigacoes.md` | Riscos éticos, legais e operacionais com controles |
| `docs/09-recomendacao-final.md` | Classificação final e proposta de piloto |
| `docs/uso-de-ia.md` | Declaração de uso de ferramentas de IA |
| `prompts/triagem_v1.txt`, `v2`, `v3` | Prompts protótipos |
| `casos/mensagens.toml` | 12 mensagens fictícias com gabarito |
| `scripts/executar_prompt.py` | Executa as versões do prompt nos casos |
| `scripts/avaliar.py` | Avalia contra o gabarito e compara versões e baseline |
| `scripts/baseline_regras.py` | Alternativa sem IA, por palavras-chave |
| `resultados/` | Saídas brutas (JSONL) e a comparação (`comparacao.md`) |
| `tests/` | Testes automáticos dos scripts |

## Ferramentas utilizadas

Python 3.11 ou superior, `requests`, `python-dotenv`, `pytest`. Modelo de linguagem: gpt-5.6-terra (OpenAI), via API. Apoio de IA no desenvolvimento: Claude (Anthropic), declarado em `docs/uso-de-ia.md` e no memorando.

## Como reproduzir os testes

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Edite o `.env` e coloque a sua chave (ele não é versionado). Depois:

```
python -m pytest -q
python scripts/executar_prompt.py --repeticoes 2
python scripts/avaliar.py resultados\execucao_<data>.jsonl
```

O primeiro comando roda os testes automáticos e não usa a chave. O segundo faz 72 chamadas ao modelo e grava a saída em `resultados/`. O terceiro compara as versões do prompt e a alternativa por regras. Os resultados de outro dia ou de outro modelo podem diferir dos que estão no memorando.

## Dados

Todas as mensagens são fictícias. Nenhum dado real de estudantes foi usado ou enviado a ferramentas externas.
