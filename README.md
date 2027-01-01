# Ondas de calor e falta de luz no Brasil

*[English version](README.en.md)*

**Em ondas de calor sem chuva, 300 lugares do Brasil tiveram cerca de 6 % mais faltas de luz não programadas do que em outros dias secos do mesmo mês. Nos dias mais quentes de todos, foram 16 % a mais. As faltas por sobrecarga subiram um terço. Um dia só um pouco mais quente não faz diferença.**

![Efeito pelo calor da onda e pela causa](figures/heat_waves_pt.png)

*Os pontos são a melhor estimativa, e as barras, a margem de 95 %. Onda aqui é do terceiro dia quente seguido em diante, sem chuva no dia, na véspera nem no dia seguinte.*

Dia quente muitas vezes acaba em temporal, e temporal também derruba a luz. Por isso olhamos só dias secos. A regra foi escrita antes de abrir os dados de 2021 a 2025.

## O que achamos

**1. Onda de calor seca traz mais faltas de luz:** +6,3 % (2,7 a 9,6), em 5.703 dias de onda de 2021 a 2025. Os cinco anos apontam para o mesmo lado, e também 2018, 2019 e 2020.

**2. Quanto mais quente, mais.**

| Terceiro dia quente em diante, mais quente que | Faltas a mais | Margem de 95 % |
|---|---|---|
| 90 % dos dias daquele lugar | +3,9 % | 1,6 a 5,8 |
| **95 %** (a regra) | **+6,3 %** | 2,7 a 9,6 |
| 97,5 % | +13,0 % | 9,1 a 17,1 |
| 99 % | +15,9 % | 9,6 a 23,5 |

Os dois primeiros dias quentes já contam: +4,9 % (3,1 a 7,1).

**3. A causa combina.** As distribuidoras anotam uma causa para cada falta.

| Causa | Em ondas de calor secas | Margem de 95 % |
|---|---|---|
| Sobrecarga | **+32 %** | 15 a 50 |
| Equipamento ou material, com a sobrecarga junto | +6 % | 3 a 9 |
| Árvores | +8 % | 0 a 16 |
| Animais, que não deveria mudar | 0 % | -5 a 6 |
| Obras programadas, que não deveria mudar | -1 % | -11 a 8 |
| Todas menos temporais e queimadas | +7 % | 3 a 10 |

Sobrecarga é só 3 % de todas as faltas. A maior parte das que aparecem a mais é falha de equipamento e outras causas.

**4. Morno não é quente.** Nos dias secos em geral, 5 graus a mais não fazem nada que dê para ver: -1,5 % (-3,7 a 0,4).

**5. Muda com a região.**

| Região | Em ondas de calor secas | Margem de 95 % |
|---|---|---|
| Sudeste e Centro-Oeste, de 12° a 20° S | +11,8 % | 6,4 a 17,4 |
| Sudeste, ao sul de 20° S | +7,5 % | 1,3 a 12,5 |
| Sul | +9,6 % | -7,6 a 20,2 |
| Norte e Nordeste | +1,4 % | -3,0 a 5,1 |

### O que não saiu limpo

- **Uma conta mais simples dá um resultado mais fraco.** Dividindo os dias de onda pelos outros dias secos do mesmo lugar, mês e dia da semana, dá +4,0 %, com margem que inclui o zero (-1,4 a 10,1).
- **Nossa primeira tentativa não viu o efeito.** Só com 2018 e 2019, e sem olhar ondas, tínhamos concluído que o calor sozinho não importava.
- Sete dias depois de uma onda há um pouco menos de faltas, -2,7 % (-5,6 a 0,3). Deveria ser zero.

### Cuidado com o arquivo de 2025

No arquivo de 2025 da agência reguladora, **cada linha está duas vezes**: 19,4 milhões de linhas para 9,7 milhões de faltas. Conferimos que toda contagem por área, dia e tipo é par, e dividimos por dois. Quem usa o arquivo sem fazer isso vê 2025 com o dobro de faltas.

## Como funciona

1. **Lugares:** 300 áreas da rede, sorteadas entre as que têm o nome de um só município e tiveram 300 ou mais faltas não programadas em 2018 e em 2019.
2. **Faltas de luz:** 5,7 milhões de faltas não programadas de 2018 a 2025, dos dados abertos da agência reguladora, a ANEEL.
3. **Tempo:** máxima do dia, chuva e vento no município, da NASA POWER.
4. **Comparação:** cada lugar com ele mesmo no mesmo mês, contando também chuva, vento, dia da semana e feriados. Seco é menos de 1 mm na véspera, no dia e no dia seguinte.
5. **Margens:** semanas inteiras do calendário são sorteadas de novo, porque uma onda de calor atinge muitos lugares ao mesmo tempo.

Tirando qualquer distribuidora, uma por vez, o resultado fica entre +5,0 % e +6,9 %.

## Ache o que precisa

| Você quer | Vá para |
|---|---|
| Todos os números desta página | [`results/effects.csv`](results/effects.csv) |
| O resultado completo, ano a ano | [`results/test.txt`](results/test.txt) |
| Os 300 lugares | [`data/places.csv`](data/places.csv) |

## Refazer

Ponha os arquivos `.parquet` de cada ano da [ANEEL](https://dadosabertos.aneel.gov.br/dataset/interrupcoes-de-energia-eletrica-nas-redes-de-distribuicao) em `data/`, com os nomes de `2018.parquet` a `2025.parquet` (cerca de 1,9 GB).

```bash
pip install numpy pandas pyarrow matplotlib
for y in 2018 2019 2020 2021 2022 2023 2024 2025; do python code/s1_count.py $y; done
python code/s2_weather.py
python code/s3_test.py
python code/s4_figure.py
```

## O que já se sabia

- Ondas de calor e faltas de luz já foram ligadas antes nos Estados Unidos, por exemplo no [Texas](https://doi.org/10.3390/su18126205).
- No Brasil, achamos textos sobre consumo, temporais e queimadas, mas nenhuma medida como esta. Procuramos na web e no Crossref em 1 de janeiro de 2027.

## Limites

- Trabalho independente, sem revisão por pares.
- **Isto não prova a causa.** A sobrecarga e o controle dos animais apontam para calor e consumo, mas o satélite pode não ver um temporal local.
- A divisão por causa, por região e por calor foi feita depois de ver o resultado principal. Só a primeira linha do que achamos segue a regra escrita antes.
- Contamos faltas de luz, não pessoas nem horas sem energia.
- O tempo vem de uma grade de cerca de 50 km. Ela não vê os pontos mais quentes dentro das cidades.
- Lugares com nome de município não representam as grandes cidades, onde um município tem muitas áreas.
- 2026 ficou de fora, porque o formato dos dados mudou.

## Citar e reusar

Veja [`CITATION.cff`](CITATION.cff). Cite também os dados: [dados abertos da ANEEL](https://dadosabertos.aneel.gov.br/) e [NASA POWER](https://power.larc.nasa.gov/). Os arquivos originais não estão copiados aqui. Código sob a [licença MIT](LICENSE). Este projeto não tem ligação com a ANEEL nem com a NASA.
