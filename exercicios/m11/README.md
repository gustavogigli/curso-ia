# Exercícios do módulo 11. Machine learning clássico

Custo de API: zero. Tudo roda no seu computador, em `C:\Users\gusta\cursos\ml`, com o ambiente `.venv` do capítulo 11.1 ativo.

Cada pasta `11.X` tem o script do capítulo (para você rodar e modificar) e um `solucao_11_X.py` com a solução dos três exercícios. Tente resolver antes de abrir as soluções. As soluções comentadas, com as saídas esperadas, estão em `solucoes.md`.

| Capítulo | Exercícios (resumo) | O que entregar |
| --- | --- | --- |
| 11.1 De MQO para ML | Variar a divisão treino/teste; R² dentro e fora da amostra; variável omitida (viés do coeficiente contra EQM de previsão) | Os cinco EQMs, a tabela de R² e dois parágrafos sobre inferência versus previsão |
| 11.2 Regressão, solução fechada e gradiente | β à mão; iterações do gradiente contra o fator $`\lvert 1 - 2\eta \rvert`$; colinearidade | Contas à mão, tabela de iterações e uma explicação do que os dados identificam |
| 11.3 Treino, validação e teste | Piso $`\sigma^2`$; variância contra $`n`$; curva de viés², variância e erro total para os graus 1 a 12 | Gráfico `vies_variancia.png` e a tabela |
| 11.4 Ridge e Lasso | Ridge e Lasso à mão; trajetória do Ridge; estabilidade da seleção do Lasso por bootstrap | Contas, tabela de $`\lambda`$ e frequências de seleção |
| 11.5 Validação cruzada | Dobras à mão; `GridSearchCV` com `TimeSeriesSplit`; regra de 1 erro padrão | Índices das dobras, tabela de RMSE e a escolha do `alpha` |
| 11.6 Regressão logística | $`p`$, log-verossimilhança e gradiente; subida do gradiente contra Newton; logit contra MPL | Contas e tabela de iterações |
| 11.7 Métricas | Métricas de uma matriz de confusão; AUC com empates; limiar por custo, F1, Gini e KS | Tabela de métricas e limiares |
| 11.8 Árvores | Gini e entropia à mão; poda por `ccp_alpha`; função `melhor_corte` | Contas e a função escrita |
| 11.9 Random forest | Variância da média; OOB contra teste; importância por impureza contra permutação | Tabelas e uma explicação do viés da impureza |
| 11.10 Gradient boosting | Rodada 2 à mão; `learning_rate` com parada antecipada; pesos de folha do XGBoost com $`\lambda`$ | Contas e a verificação com o XGBoost |
| 11.11 Pipelines | Padronização e one-hot à mão; logit contra floresta no mesmo pipeline; `log1p` e importância por permutação | Pipeline funcionando e a tabela de importâncias |
| 11.12 k-means e PCA | k-means à mão; PCA padronizada contra bruta; reconstrução da curva de juros | Contas e a tabela de RMSE de reconstrução |
| 11.13 Projeto de crédito | Tabela de modelos com IC; custos diferentes; variáveis sensíveis e desempenho por grupo | O `README.md` de uma página do projeto |

Cada exercício aponta para a seção "Exercícios" do capítulo correspondente na apostila (módulo 11). Rode os scripts a partir da pasta do capítulo, por exemplo `cd ~\cursos\ml` depois de copiar a pasta `11.X` para lá.
