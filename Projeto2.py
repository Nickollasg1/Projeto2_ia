from sklearn.datasets import make_moons
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt


def main():
    # Gera um conjunto sintético binário com duas classes e ruído controlado.
    x, y = make_moons(n_samples=600, noise=0.30, random_state=42)

    # Define os limites de complexidade a comparar e mantém as proporções das
    # classes em cada uma das cinco partições da validação cruzada.
    profundidades = [1, 2, 3, 4, 5, 6, 8, 12, 16]
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    # Guarda as médias de F1 para comparar o ajuste nos dados de treino e validação.
    f1_treino = []
    f1_validacao = []
    desvios_f1_validacao = []

    # Cada linha resume as métricas médias das cinco partições para uma profundidade.
    print("Prof. | F1 treino | F1 validação | Precisão | Recall | DP F1 validação")
    for profundidade in profundidades:
        modelo = DecisionTreeClassifier(max_depth=profundidade, random_state=42)
        scores = cross_validate(
            modelo,
            x,
            y,
            cv=cv,
            scoring=["f1", "precision", "recall"],
            return_train_score=True,
        )

        # O scikit-learn calcula essas métricas como médias por partição;
        # F1, precisão e recall usam a classe 1 como classe positiva.
        treino = scores["train_f1"].mean()
        validacao = scores["test_f1"].mean()
        precisao = scores["test_precision"].mean()
        recall = scores["test_recall"].mean()
        desvio = scores["test_f1"].std()

        f1_treino.append(treino)
        f1_validacao.append(validacao)
        desvios_f1_validacao.append(desvio)
        print(
            f"{profundidade:5} | {treino:9.4f} | {validacao:12.4f} | "
            f"{precisao:8.4f} | {recall:6.4f} | {desvio:.4f}"
        )

    # Seleciona a profundidade de maior F1 médio de validação entre as opções testadas.
    melhor = max(range(len(profundidades)), key=lambda i: f1_validacao[i])
    print(
        f"\nMelhor profundidade entre as avaliadas: {profundidades[melhor]} "
        f"(F1 médio de validação: {f1_validacao[melhor]:.4f} "
        f"± {desvios_f1_validacao[melhor]:.4f})"
    )

    # Compara o desempenho nas partições de treino e validação ao variar a profundidade.
    plt.plot(profundidades, f1_treino, "o-", label="Treino")
    plt.plot(profundidades, f1_validacao, "s-", label="Validação")
    plt.xlabel("Profundidade máxima (max_depth)")
    plt.ylabel("F1 médio nas partições")
    plt.xticks(profundidades)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()

    # Salva o gráfico no diretório de execução e o exibe na tela.
    plt.savefig("grafico_projeto2.png", dpi=200)
    plt.show()


# Permite importar este arquivo sem executar o experimento automaticamente.
if __name__ == "__main__":
    main()
