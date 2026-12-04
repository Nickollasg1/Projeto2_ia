# Projeto 2: avaliação de árvores de decisão

## Objetivo

O projeto analisa como a profundidade máxima de uma árvore de decisão afeta seu desempenho de classificação e compara os resultados em treino e validação.

## Dados e método

O script gera um conjunto sintético de duas classes usando `make_moons`, com 600 amostras, ruído de 0,30 e semente aleatória 42. Em seguida, avalia árvores de decisão com profundidades máximas de 1, 2, 3, 4, 5, 6, 8, 12 e 16.

A avaliação usa validação cruzada estratificada em cinco partições, com embaralhamento e semente fixa. Para cada profundidade, são calculados F1, precisão e recall na validação, além do F1 no treino. O script também informa o desvio padrão do F1 entre as partições de validação e identifica a profundidade com maior F1 médio de validação. As métricas de precisão, recall e F1 consideram a classe 1 como positiva.

## Arquivos

- `Projeto2.py`: gera os dados, executa as avaliações, imprime os resultados no terminal e cria o gráfico comparativo.
- `grafico_projeto2.png`: gráfico do F1 médio em treino e validação para cada profundidade avaliada. O script salva ou atualiza esse arquivo no diretório de execução.

## Como executar

Instale Python e as bibliotecas `scikit-learn` e `matplotlib`. Depois, no diretório do projeto, execute:

```bash
python Projeto2.py
```

O programa apresenta uma tabela com as métricas e a melhor profundidade encontrada. Também salva o gráfico em `grafico_projeto2.png` e tenta exibi-lo na tela.
