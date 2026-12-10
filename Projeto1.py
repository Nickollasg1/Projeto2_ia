"""Compara BFS e DFS em grids com obstáculos (projeto D1)."""

from collections import deque
from pathlib import Path
import random
import statistics
import time


TAMANHOS = (5, 8, 11, 14, 17, 20)
REPETICOES = 10
ACOES = ((-1, 0), (0, 1), (1, 0), (0, -1))  # cima, direita, baixo, esquerda
ALGORITMOS = ("BFS", "DFS")


def criar_grid(n, semente):
    """Sorteia obstáculos e abre um corredor para garantir solução."""
    rng = random.Random(semente)
    bloqueadas = {(r, c) for r in range(n) for c in range(n)
                  if rng.random() < 0.20}
    for c in range(n):
        bloqueadas.discard((0, c))
    for r in range(n):
        bloqueadas.discard((r, n - 1))
    return bloqueadas


def vizinhos(posicao, n, bloqueadas):
    """Produz as casas livres adjacentes."""
    r, c = posicao
    for dr, dc in ACOES:
        proximo = (r + dr, c + dc)
        if 0 <= proximo[0] < n and 0 <= proximo[1] < n and proximo not in bloqueadas:
            yield proximo


def buscar(n, bloqueadas, algoritmo):
    """Busca até a meta e mede tempo, estados descobertos e fronteira máxima."""
    inicio, meta = (0, 0), (n - 1, n - 1)
    pais = {inicio: None}  # marca estados na descoberta para evitar ciclos
    fronteira = deque([inicio]) if algoritmo == "BFS" else [inicio]
    max_fronteira = 1

    t0 = time.perf_counter()
    while fronteira:
        atual = fronteira.popleft() if algoritmo == "BFS" else fronteira.pop()
        if atual == meta:
            break
        for proximo in vizinhos(atual, n, bloqueadas):
            if proximo not in pais:
                pais[proximo] = atual
                fronteira.append(proximo)
        max_fronteira = max(max_fronteira, len(fronteira))

    if meta not in pais:
        raise RuntimeError("O grid deveria ter uma rota até a meta.")
    return {
        "tempo": time.perf_counter() - t0,
        "gerados": len(pais),
        "fronteira": max_fronteira,
    }


def executar():
    """Roda BFS e DFS nos mesmos dez mapas para cada tamanho."""
    dados = []
    for n in TAMANHOS:
        for repeticao in range(REPETICOES):
            mapa = criar_grid(n, 2026 + n * 100 + repeticao)
            for algoritmo in ALGORITMOS:
                dados.append({"n": n, "algoritmo": algoritmo,
                              **buscar(n, mapa, algoritmo)})
    return dados


def salvar_grafico(dados, pasta, metrica, titulo, arquivo):
    """Salva gráfico de linhas SVG das médias por tamanho."""
    w, h, margem = 700, 400, 65
    topo, base = 55, h - 60
    medias = {alg: [statistics.mean(d[metrica] for d in dados
                                    if d["n"] == n and d["algoritmo"] == alg)
                    for n in TAMANHOS] for alg in ALGORITMOS}
    max_y = max(max(v) for v in medias.values()) * 1.1 or 1
    x = lambda i: margem + i * (w - 2 * margem) / (len(TAMANHOS) - 1)
    y = lambda v: base - v * (base - topo) / max_y
    cores = {"BFS": "#1769aa", "DFS": "#e87500"}
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">',
           f'<text x="{w/2}" y="28" text-anchor="middle">{titulo}</text>']

    for i in range(5):
        valor = max_y * i / 4
        yy = y(valor)
        svg.append(f'<path d="M{margem},{yy:.1f} H{w-margem}" stroke="#ddd"/>')
        svg.append(f'<text x="{margem-8}" y="{yy+4:.1f}" text-anchor="end">{valor:.3g}</text>')
    for i, n in enumerate(TAMANHOS):
        svg.append(f'<text x="{x(i):.1f}" y="{base+20}" text-anchor="middle">{n}</text>')
    for alg in ALGORITMOS:
        pontos = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(medias[alg]))
        svg.append(f'<polyline points="{pontos}" fill="none" stroke="{cores[alg]}" stroke-width="2"/>')
        for i, valor in enumerate(medias[alg]):
            svg.append(f'<circle cx="{x(i):.1f}" cy="{y(valor):.1f}" r="4" fill="{cores[alg]}"/>')
        svg.append(f'<text x="{w-55}" y="{topo+18*ALGORITMOS.index(alg)}" fill="{cores[alg]}">{alg}</text>')
    svg.append(f'<text x="{w/2}" y="{h-15}" text-anchor="middle">Lado do grid</text></svg>')
    (pasta / arquivo).write_text("\n".join(svg), encoding="utf-8")


def main():
    pasta = Path(__file__).resolve().parent / "resultados_projeto1"
    pasta.mkdir(exist_ok=True)
    dados = executar()
    for metrica, titulo, arquivo in (
        ("tempo", "Tempo médio (s)", "tempo.svg"),
        ("gerados", "Estados gerados (média)", "estados_gerados.svg"),
        ("fronteira", "Fronteira máxima (média)", "fronteira_maxima.svg"),
    ):
        salvar_grafico(dados, pasta, metrica, titulo, arquivo)
    print(f"Gráficos salvos em {pasta}")


if __name__ == "__main__":
    main()