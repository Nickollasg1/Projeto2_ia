from sklearn.datasets import make_moons
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate
import matplotlib.pyplot as plt

# Dados de duas classes, com ruido controlado
X, y = make_moons(n_samples=600, noise=0.30, random_state=42)
profundidades = [1, 2, 3, 4, 5, 6, 8, 12, 16]
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

f1_treino = []
f1_validacao = []

print('Prof. | F1 treino | F1 valid. | Precisao | Recall | DP F1 valid.')
for profundidade in profundidades:
    modelo = DecisionTreeClassifier(max_depth=profundidade, random_state=42)
    scores = cross_validate(
        modelo, X, y, cv=cv,
        scoring=['f1', 'precision', 'recall'],
        return_train_score=True
    )
    treino = scores['train_f1'].mean()
    validacao = scores['test_f1'].mean()
    precisao = scores['test_precision'].mean()
    recall = scores['test_recall'].mean()
    desvio = scores['test_f1'].std()
    f1_treino.append(treino)
    f1_validacao.append(validacao)
    print(f'{profundidade:5} | {treino:9.4f} | {validacao:9.4f} | '
          f'{precisao:8.4f} | {recall:6.4f} | {desvio:.4f}')

melhor = f1_validacao.index(max(f1_validacao))
print(f'\nMelhor profundidade: {profundidades[melhor]}')

plt.plot(profundidades, f1_treino, 'o-', label='Treino')
plt.plot(profundidades, f1_validacao, 's-', label='Validacao')
plt.xlabel('Profundidade maxima (max_depth)')
plt.ylabel('F1-Score medio')
plt.xticks(profundidades)
plt.ylim(0.75, 1.02)
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig('grafico_projeto2.png', dpi=200)
plt.show()
