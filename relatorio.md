# Projeto — Metaheurística para o Problema do Caixeiro Viajante

## 1. Identificação

**Autora:** Sara Natielle da Silva

**Disciplina:** Introdução à Otimização

**Professor:** Everton Santi

**Instituição:** Universidade Federal do Rio Grande do Norte (UFRN)

## 2. Problema estudado

O Problema do Caixeiro Viajante (Traveling Salesperson Problem — TSP)
consiste em encontrar uma rota de menor custo que visite cada cidade
exatamente uma vez e retorne à cidade inicial.

Foram utilizadas quatro instâncias de referência:

| Instância | Número de cidades | Ótimo conhecido |
|---|---:|---:|
| berlin52 | 52 | 7542 |
| kroA100 | 100 | 21282 |
| ch150 | 150 | 6528 |
| kroA200 | 200 | 29368 |

As distâncias seguem a convenção EUC_2D da TSPLIB: distância euclidiana
arredondada para o inteiro mais próximo.

## 3. Método implementado

Foi implementada a metaheurística Simulated Annealing (Recozimento
Simulado), utilizando movimentos 2-opt para explorar soluções vizinhas.

O Simulated Annealing aceita movimentos que melhoram a solução atual.
Também pode aceitar movimentos piores, com probabilidade
exp(-delta/T), em que delta é o aumento do custo e T é a temperatura
atual. Esse mecanismo permite explorar regiões diferentes do espaço
de soluções e reduzir a dependência de melhorias imediatas.

A temperatura diminui gradualmente ao longo da execução.

### 3.1 Representação da solução

Uma solução é representada por uma lista ordenada de cidades.
A rota é fechada, pois a última cidade da lista corresponde ao retorno
à cidade inicial.

Cada cidade aparece uma única vez antes do retorno.

### 3.2 Solução inicial

A solução inicial é construída pela heurística do vizinho mais próximo,
começando pela cidade 1. Em cada etapa, seleciona-se a cidade não
visitada mais próxima da cidade atual.

Para cada instância, a mesma rota inicial determinística é utilizada
nas dez execuções. A semente controla as escolhas aleatórias da
metaheurística.

### 3.3 Vizinhança e operadores

O movimento 2-opt seleciona dois índices da rota e inverte o segmento
entre eles. Movimentos que não produzem um segmento de pelo menos
três posições são ignorados.

A rota candidata é avaliada pelo custo total. O movimento é aceito
quando melhora a solução ou quando satisfaz o critério probabilístico
do Simulated Annealing.

A melhor solução encontrada durante a busca é armazenada, mesmo que
a solução atual posteriormente fique pior.

## 4. Critério de parada

A execução termina quando a temperatura deixa de ser superior à
temperatura final.

A temperatura inicial é reduzida multiplicativamente pelo fator de
resfriamento após cada ciclo de iterações. Cada temperatura possui
um ciclo de 100 tentativas de movimento.

Portanto, o critério de parada é definido pela temperatura final,
com um número fixo de tentativas por nível de temperatura.

## 5. Protocolo experimental

Foram realizadas dez execuções para cada uma das quatro instâncias,
totalizando 40 execuções.

As sementes utilizadas foram 0, 1, 2, 3, 4, 5, 6, 7, 8 e 9 em cada
instância.

### 5.1 Parâmetros

| Parâmetro | Valor |
|---|---:|
| Temperatura inicial | 1000,0 |
| Temperatura final | 0,1 |
| Fator de resfriamento | 0,995 |
| Iterações por temperatura | 100 |
| Número de sementes por instância | 10 |
| Número total de execuções | 40 |

Os parâmetros foram mantidos constantes nas quatro instâncias.

### 5.2 Ambiente experimental

| Item | Especificação |
|---|---|
| Sistema operacional | Linux 6.6.159+ |
| Python | 3.13.18 |
| Processador | Intel Xeon CPU @ 2.20 GHz |
| Processadores lógicos disponíveis | 2 |
| Memória RAM visível | 12,67 GiB |
| Ambiente | Google Colab |

## 6. Resultados experimentais

A tabela apresenta o melhor custo encontrado, a média dos custos,
o desvio-padrão amostral, o tempo médio e o gap da melhor solução
em relação ao ótimo conhecido.

O gap percentual é calculado por:

gap = (melhor custo - ótimo conhecido) / ótimo conhecido × 100.

| Instância | Melhor custo | Média | Desvio-padrão amostral | Tempo médio (s) | Gap (%) |
|---|---:|---:|---:|---:|---:|
| berlin52 | 7732 | 7940,8 | 157,704 | 2,990 | 2,519 |
| kroA100 | 22850 | 23425,9 | 462,005 | 5,211 | 7,368 |
| ch150 | 7278 | 7500,2 | 156,341 | 7,181 | 11,489 |
| kroA200 | 32907 | 34439,9 | 774,428 | 10,079 | 12,051 |

Os resultados individuais das execuções estão registrados em
`resultados_simulated_annealing.csv`. O resumo estatístico está
disponível em `resumo_simulated_annealing.csv`.

## 7. Análise dos resultados

A instância berlin52 apresentou o melhor resultado relativo, com gap
de 2,519%. Isso indica que a melhor rota encontrada ficou próxima do
ótimo conhecido.

Na instância kroA100, o gap da melhor solução foi de 7,368%.
Nas instâncias ch150 e kroA200, os gaps foram de 11,489% e 12,051%,
respectivamente.

Os resultados indicam que o algoritmo encontrou soluções viáveis
nas quatro instâncias, mas a qualidade relativa da melhor solução
variou conforme a instância.

O tempo médio de execução aumentou com o tamanho das instâncias:
aproximadamente 2,99 segundos para berlin52 e 10,08 segundos para
kroA200. Esse comportamento é compatível com o aumento do custo
computacional de avaliar e manipular rotas maiores.

A variação dos custos entre as sementes mostra que a aleatoriedade
influencia os resultados. O desvio-padrão amostral permite observar
essa dispersão, enquanto o melhor custo representa o resultado mais
favorável encontrado nas dez execuções.

Uma limitação do experimento é a utilização de uma única configuração
de parâmetros. Testar outras temperaturas, fatores de resfriamento
e quantidades de iterações poderia ajudar a avaliar se a qualidade
das soluções pode ser melhorada, especialmente nas instâncias maiores.

## 8. Conclusão

O projeto implementou e avaliou o Simulated Annealing para o Problema
do Caixeiro Viajante em quatro instâncias TSPLIB.

Foram realizadas 40 execuções com sementes fixas, permitindo comparar
a qualidade das soluções e os tempos de execução. A melhor solução
relativa foi obtida para berlin52, enquanto as instâncias maiores
apresentaram gaps superiores.

O experimento demonstra a aplicação de uma metaheurística com
aceitação probabilística de movimentos, resfriamento gradual e
avaliação experimental reproduzível.

## 9. Arquivos do projeto

- `simulated_annealing.py`: código-fonte do algoritmo e dos experimentos.
- `README.md`: instruções de execução e reprodução.
- `resultados_simulated_annealing.csv`: dados individuais das 40 execuções.
- `resumo_simulated_annealing.csv`: estatísticas agregadas.
- `relatorio.md`: documentação do problema, método e resultados.
- Arquivos `.tsp`: instâncias utilizadas nos experimentos.
