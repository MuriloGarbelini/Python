grafo_entregas = {
    'A': {'B': 10, 'C': 20, 'D': 15},
    'B': {'A': 10, 'C': 25, 'E': 30},
    'C': {'A': 20, 'B': 25, 'D': 35, 'E': 40},
    'D': {'A': 15, 'C': 35, 'E': 45},
    'E': {'B': 30, 'C': 40, 'D': 45}
}

atracoes = {
    'B': 'Clube Aquático',
    'C': 'Show da Turma da Mônica',
    'E': 'Apresentação de um Coral'
}

bonus_atracao = {
    'A': 0,
    'B': 5,
    'C': 5,
    'D': 0,
    'E': 5
}

import heapq

def busca_gulosa_viagem(grafo, inicio, objetivo):
    fila = [(0, inicio, [inicio])]
    dist = {inicio: 0}
    visitados = set()

    while fila:
        custo_ajustado, atual, caminho = heapq.heappop(fila)
        if atual == objetivo:
            return caminho, custo_ajustado
        if atual in visitados:
            continue
        visitados.add(atual)

        for vizinho, custo in grafo[atual].items():
            if vizinho in visitados:
                continue
            novo_custo = custo_ajustado + custo - bonus_atracao.get(vizinho, 0)
            if novo_custo < dist.get(vizinho, float('inf')):
                dist[vizinho] = novo_custo
                heapq.heappush(fila, (novo_custo, vizinho, caminho + [vizinho]))

    return None, None


def calcular_custo_real(grafo, caminho):
    return sum(grafo[caminho[i]][caminho[i + 1]] for i in range(len(caminho) - 1))


inicio = 'A'
objetivo = 'E'

caminho, custo_efetivo = busca_gulosa_viagem(grafo_entregas, inicio, objetivo)

if caminho is None:
    print("Nenhum caminho encontrado.")
else:
    custo_real = calcular_custo_real(grafo_entregas, caminho)
    print("Caminho encontrado:", " -> ".join(caminho))
    print("Custo total:", custo_real)
    print("Custo efetivo com bônus:", custo_efetivo)

    print("\nAtrações no caminho:")
    for cidade in caminho:
        if cidade in atracoes:
            print(f"{cidade}: {atracoes[cidade]}")