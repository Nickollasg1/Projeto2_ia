# Descrição dos Projetos 1 e 2

## Projeto 1: comparação entre BFS e DFS em grids com obstáculos

O arquivo `Projeto1.py` compara dois algoritmos de busca, BFS e DFS, em grades com obstáculos. Cada grade tem início no canto superior esquerdo e objetivo no canto inferior direito. Os obstáculos são gerados aleatoriamente, mas um corredor é mantido livre para garantir que exista uma rota.

O experimento avalia grades de tamanhos 5, 8, 11, 14, 17 e 20. Para cada tamanho, são criados dez mapas, e os dois algoritmos são executados nos mesmos mapas. O script registra o tempo de busca, a quantidade de estados descobertos e o tamanho máximo da fronteira de busca.

Ao final, são gerados três gráficos em formato SVG, salvos na pasta `resultados_projeto1`: `tempo.svg`, `estados_gerados.svg` e `fronteira_maxima.svg`. O projeto usa bibliotecas incluídas no Python.

## Projeto 2: impacto da profundidade máxima de uma árvore de decisão na generalização

O arquivo `Projeto2.py` avalia como a profundidade máxima de uma árvore de decisão influencia a classificação. Para isso, gera um conjunto sintético com 600 amostras e duas classes, usando a função `make_moons`.

O script compara árvores com profundidades máximas de 1, 2, 3, 4, 5, 6, 8, 12 e 16. A avaliação usa validação cruzada estratificada com cinco partições. Para cada profundidade, calcula o F1 no treino e na validação, além da precisão, do recall e do desvio padrão do F1 na validação. Depois, informa qual das profundidades avaliadas obteve o maior F1 médio de validação.

Os resultados são apresentados no terminal. O script também cria o gráfico `grafico_projeto2.png`, que compara o F1 médio de treino e validação. Para executar esse projeto, são necessárias as bibliotecas `scikit-learn` e `matplotlib`.

## Como executar

Execute cada arquivo Python a partir do terminal:

```bash
python Projeto1.py
```
```bash
python Projeto2.py
```

O primeiro script salva os gráficos SVG na pasta `resultados_projeto1`. O segundo apresenta as métricas no terminal, salva o gráfico PNG e tenta exibi-lo na tela.
