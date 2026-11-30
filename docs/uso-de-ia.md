# Uso de ferramentas de IA

| Ferramenta | Para que foi usada | Como o resultado foi verificado |
| --- | --- | --- |
| Claude (Anthropic) | Nível Básico: estrutura do repositório e dos documentos; decomposição inicial das atividades; rascunho da análise de F2 e F3; rascunho do prompt protótipo, dos casos de teste e do script opcional; redação do registro dos testes a partir das saídas que eu forneci. Nível Intermediário: rascunho das versões 2 e 3 do prompt, dos critérios, dos casos M08 a M12, dos scripts de execução e de avaliação, do baseline por regras e da redação da comparação dos resultados. Nível Avançado: rascunho da análise de riscos e controles (`docs/08`), da classificação final e da proposta de piloto (`docs/09`), com consulta a textos da LGPD na internet | Conferi o conteúdo com as especificações dos níveis. Executei os testes e comparei os resultados com o gabarito. Os números do relatório foram gerados por `scripts/avaliar.py` a partir do arquivo de resultados e conferidos com as saídas brutas. Os testes automáticos do repositório passam. Conferi as referências à LGPD citadas e as submeto à validação do encarregado de dados |
| gpt-5.6-terra (OpenAI), via API | Executar o prompt de triagem nas mensagens fictícias: 14 execuções no Básico (v1, 7 casos, 2 repetições) e 72 no Intermediário (v1, v2 e v3, 12 casos, 2 repetições) | Respostas guardadas sem edição em `resultados/execucao_20261129_215316.jsonl` e `resultados/execucao_20261129_220310.jsonl`, e analisadas em `docs/03-testes.md` e `docs/07-resultados-intermediario.md` |

Nenhum dado real de estudantes foi enviado a ferramentas de IA. Todas as mensagens são fictícias.

A análise, as conclusões e as recomendações são de minha responsabilidade.
