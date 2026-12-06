# Metaheurística para o Problema do Caixeiro Viajante (TSP)

## Autoria

Projeto individual.

**Autora:** Sara Natielle da Silva
**Disciplina:** Introdução à Otimização
**Professor:** Everton Santi

## Descrição

Este projeto implementa a metaheurística Simulated Annealing
(Recozimento Simulado) para o Problema do Caixeiro Viajante (TSP).

O algoritmo foi avaliado em quatro instâncias TSPLIB:
- berlin52
- kroA100
- ch150
- kroA200

## Método

A solução inicial é construída pela heurística do vizinho mais próximo,
começando pela cidade 1.

A vizinhança utiliza movimentos 2-opt, que invertem um segmento da rota.
O Simulated Annealing aceita movimentos que melhoram a solução e pode
aceitar movimentos piores com uma probabilidade que diminui conforme
a temperatura é reduzida.

## Parâmetros

- Temperatura inicial: 1000.0
- Temperatura final: 0.1
- Fator de resfriamento: 0.995
- Iterações por temperatura: 100
- Sementes: 0 a 9 para cada instância
- Total: 40 execuções

## Requisitos

- Python 3.10 ou superior
- Bibliotecas da biblioteca padrão do Python

Não são necessárias bibliotecas externas para executar o código-fonte.

## Arquivos necessários

Coloque na mesma pasta:
- `simulated_annealing.py`
- `berlin52.tsp`
- `kroA100.tsp`
- `ch150.tsp`
- `kroA200.tsp`

## Como executar

No terminal, entre na pasta do projeto e execute:

```bash
python simulated_annealing.py
```

O programa executa os experimentos e gera:
- `resultados_simulated_annealing.csv`
- `resumo_simulated_annealing.csv`

## Reprodutibilidade

As sementes são fixadas de 0 a 9 em cada instância. Os parâmetros
do algoritmo são definidos no próprio código.

Os tempos de execução podem variar conforme o hardware e a carga
do sistema. Para reproduzir a comparação, utilize as mesmas instâncias,
parâmetros e sementes.

## Resultados

Os resultados experimentais, incluindo custos, gaps, tempos e
estatísticas, são apresentados em `relatorio.md`.
