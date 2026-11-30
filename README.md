# P1 · Análise de viabilidade para um caso real

Projeto individual do curso Trends IA. Pergunta motriz: **esse problema deveria realmente ser resolvido com inteligência artificial?**

Caso: uma instituição de educação digital recebe milhares de mensagens de estudantes (matrícula, documentos, pagamentos, calendário acadêmico, revisão de notas, acesso ao AVA, solicitações administrativas) e considera usar IA para classificar, priorizar, encaminhar, redigir respostas, enviar respostas simples e apoiar decisões.

Este repositório é um projeto de **análise e experimentação**. Não há sistema final, banco de dados, interface nem integração. Só mensagens fictícias são usadas.

## Estado das entregas

| Nível | Tag | Situação |
| --- | --- | --- |
| Básico | `p1-basico` | Entregue |
| Intermediário | `p1-intermediario` | Entregue |
| Avançado | `p1-avancado` | Em andamento |

## Estrutura

| Caminho | Conteúdo |
| --- | --- |
| `docs/01-decomposicao.md` | Proposta separada em atividades menores, com o tipo de cada uma |
| `docs/02-funcionalidades.md` | Análise aprofundada de três funcionalidades |
| `prompts/triagem_v1.txt` | Prompt protótipo da funcionalidade adequada a LLM |
| `casos/mensagens.toml` | Mensagens fictícias de teste |
| `docs/03-testes.md` | Registro das execuções do prompt e leitura dos resultados |
| `docs/04-analise-inicial.md` | Síntese: o que a evidência indica por funcionalidade |
| `docs/05-criterios.md` | Critérios de avaliação e conjunto de 12 casos |
| `docs/06-versoes-do-prompt.md` | Três versões do prompt e o motivo de cada mudança |
| `docs/07-resultados-intermediario.md` | Comparação das versões e conclusões |
| `docs/08-riscos-e-mitigacoes.md` | Riscos éticos, legais e operacionais com controles concretos |
| `docs/09-recomendacao-final.md` | Classificação final por funcionalidade e proposta de piloto |
| `docs/uso-de-ia.md` | Declaração de uso de ferramentas de IA |
| `scripts/executar_prompt.py` | Executa uma ou mais versões do prompt nos casos |
| `scripts/avaliar.py` | Avalia contra o gabarito e compara versões e baseline |
| `scripts/baseline_regras.py` | Alternativa sem IA, por palavras-chave |
| `resultados/` | Saídas das execuções (JSONL) |

## Como executar os testes

Você pode colar o prompt em uma interface de IA e registrar as respostas em `docs/03-testes.md`, ou usar o script opcional:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env      (edite e coloque a sua chave)
python scripts/executar_prompt.py --repeticoes 2
python scripts/avaliar.py resultados/execucao_<data>.jsonl
```

A chave fica somente no `.env`, que não é versionado.

## Entrega do nível Básico

1. Preencha os documentos `docs/01` a `docs/04` com a sua análise (os arquivos trazem perguntas-guia).
2. Execute o prompt com pelo menos três exemplos e registre os resultados.
3. `git add . && git commit -m "docs: conclui nivel basico" && git push`
4. `git tag p1-basico && git push origin p1-basico`
