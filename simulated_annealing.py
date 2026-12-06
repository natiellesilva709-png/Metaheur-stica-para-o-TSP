import math
import random
import time
import csv
import os
import platform
import statistics


INSTANCIAS = {
    "berlin52": 7542,
    "kroA100": 21282,
    "ch150": 6528,
    "kroA200": 29368
}

SEMENTES = list(range(10))

PARAMETROS = {
    "temperatura_inicial": 1000.0,
    "temperatura_final": 0.1,
    "fator_resfriamento": 0.995,
    "iteracoes_por_temperatura": 100
}


def ler_instancia(arquivo):
    coordenadas = []
    lendo = False

    with open(arquivo, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()

            if linha == "NODE_COORD_SECTION":
                lendo = True
                continue

            if linha == "EOF":
                break

            if lendo:
                partes = linha.split()
                if len(partes) >= 3:
                    coordenadas.append((
                        int(partes[0]),
                        float(partes[1]),
                        float(partes[2])
                    ))

    if not coordenadas:
        raise ValueError(f"Nenhuma coordenada encontrada em {arquivo}")

    distancias = {}
    for cidade_i, xi, yi in coordenadas:
        for cidade_j, xj, yj in coordenadas:
            if cidade_i != cidade_j:
                distancia = math.sqrt(
                    (xi - xj) ** 2 + (yi - yj) ** 2
                )
                distancias[(cidade_i, cidade_j)] = int(distancia + 0.5)

    return len(coordenadas), distancias, coordenadas


def calcular_custo_rota(distancias, rota):
    return sum(
        distancias[(rota[i], rota[i + 1])]
        for i in range(len(rota) - 1)
    )


def vizinho_mais_proximo(distancias, origem=1):
    cidades = sorted(set(i for i, j in distancias))
    nao_visitadas = set(cidades) - {origem}
    rota = [origem]
    atual = origem

    while nao_visitadas:
        proxima = min(
            nao_visitadas,
            key=lambda cidade: distancias[(atual, cidade)]
        )
        rota.append(proxima)
        nao_visitadas.remove(proxima)
        atual = proxima

    rota.append(origem)
    return rota, calcular_custo_rota(distancias, rota)


def simulated_annealing(
    distancias,
    rota_inicial,
    temperatura_inicial=1000.0,
    temperatura_final=0.1,
    fator_resfriamento=0.995,
    iteracoes_por_temperatura=100,
    seed=42
):
    inicio = time.perf_counter()
    rng = random.Random(seed)

    rota = list(rota_inicial)
    if rota[0] == rota[-1]:
        rota.pop()

    n = len(rota)

    if n < 4 or len(set(rota)) != n:
        raise ValueError("Rota inicial inválida.")

    def custo(caminho):
        return sum(
            distancias[(caminho[i], caminho[(i + 1) % n])]
            for i in range(n)
        )

    custo_atual = custo(rota)
    melhor_rota = rota.copy()
    melhor_custo = custo_atual
    temperatura = temperatura_inicial
    iteracoes = 0
    movimentos_aceitos = 0

    while temperatura > temperatura_final:
        for _ in range(iteracoes_por_temperatura):
            i, j = sorted(rng.sample(range(n), 2))

            if j - i < 2:
                continue

            candidata = rota.copy()
            candidata[i:j + 1] = reversed(candidata[i:j + 1])
            novo_custo = custo(candidata)
            diferenca = novo_custo - custo_atual

            if diferenca < 0 or rng.random() < math.exp(
                -diferenca / temperatura
            ):
                rota = candidata
                custo_atual = novo_custo
                movimentos_aceitos += 1

                if custo_atual < melhor_custo:
                    melhor_rota = rota.copy()
                    melhor_custo = custo_atual

            iteracoes += 1

        temperatura *= fator_resfriamento

    melhor_rota.append(melhor_rota[0])
    tempo = time.perf_counter() - inicio

    return melhor_rota, melhor_custo, tempo, iteracoes, movimentos_aceitos


def executar_experimentos():
    resultados = []

    print("=== AMBIENTE EXPERIMENTAL ===")
    print("Sistema:", platform.platform())
    print("Python:", platform.python_version())
    print("Processadores lógicos:", os.cpu_count())

    for nome, referencia in INSTANCIAS.items():
        arquivo = nome + ".tsp"
        n, distancias, _ = ler_instancia(arquivo)
        rota_inicial, custo_inicial = vizinho_mais_proximo(distancias)

        print(f"\nInstância: {nome} ({n} cidades)")

        for seed in SEMENTES:
            rota, custo, tempo, iteracoes, aceitos = simulated_annealing(
                distancias,
                rota_inicial,
                **PARAMETROS,
                seed=seed
            )

            gap = (custo - referencia) / referencia * 100

            resultados.append({
                "instancia": nome,
                "seed": seed,
                "custo_inicial": custo_inicial,
                "melhor_custo": custo,
                "gap_percentual": gap,
                "tempo_segundos": tempo,
                "iteracoes": iteracoes,
                "movimentos_aceitos": aceitos
            })

            print(
                f"seed={seed}: custo={custo}, "
                f"gap={gap:.2f}%, tempo={tempo:.2f}s"
            )

    campos = list(resultados[0].keys())

    with open(
        "resultados_simulated_annealing.csv",
        "w", newline="", encoding="utf-8"
    ) as f:
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(resultados)

    resumo = []

    for nome in INSTANCIAS:
        grupo = [
            r for r in resultados if r["instancia"] == nome
        ]
        custos = [r["melhor_custo"] for r in grupo]
        gaps = [r["gap_percentual"] for r in grupo]
        tempos = [r["tempo_segundos"] for r in grupo]

        resumo.append({
            "instancia": nome,
            "melhor_custo": min(custos),
            "media_custo": statistics.mean(custos),
            "desvio_padrao_amostral": statistics.stdev(custos),
            "tempo_medio_segundos": statistics.mean(tempos),
            "gap_melhor_percentual": min(gaps)
        })

    with open(
        "resumo_simulated_annealing.csv",
        "w", newline="", encoding="utf-8"
    ) as f:
        escritor = csv.DictWriter(
            f, fieldnames=list(resumo[0].keys())
        )
        escritor.writeheader()
        escritor.writerows(resumo)

    print("\n=== RESUMO ===")
    for linha in resumo:
        print(linha)

    print("\n40 execuções concluídas.")
    print("Arquivos CSV salvos.")


if __name__ == "__main__":
    executar_experimentos()
