# Heat waves and power outages in Brazil

*[Versão em português](README.md)*

**In dry heat waves, 300 places in Brazil had about 6 % more unplanned power outages than on other dry days of the same month. On the very hottest days it was 16 %. Outages from overload went up by a third. A day that is only a little warmer makes no difference.**

![Effect by how hot the wave is, and by cause](figures/heat_waves.png)

*Dots are the best estimate, bars the 95 % range. A wave here is the third hot day in a row or later, with no rain on the day, the day before or the day after.*

Hot days often end in a storm, and storms also cut the power. So we look only at dry days. The rule was written before opening the data of 2021 to 2025.

## Findings

**1. Dry heat waves bring more outages:** +6.3 % (2.7 to 9.6), in 5,703 wave days from 2021 to 2025. All five years are on the same side, and so are 2018, 2019 and 2020.

**2. The hotter, the more.**

| Third hot day or later, hotter than | More outages | 95 % range |
|---|---|---|
| 90 % of the days of that place | +3.9 % | 1.6 to 5.8 |
| **95 %** (the rule) | **+6.3 %** | 2.7 to 9.6 |
| 97.5 % | +13.0 % | 9.1 to 17.1 |
| 99 % | +15.9 % | 9.6 to 23.5 |

The first two hot days already count: +4.9 % (3.1 to 7.1).

**3. The cause fits.** The companies write down a cause for each outage.

| Cause | In dry heat waves | 95 % range |
|---|---|---|
| Overload | **+32 %** | 15 to 50 |
| Equipment or material, overload included | +6 % | 3 to 9 |
| Trees | +8 % | 0 to 16 |
| Animals, which should not change | 0 % | -5 to 6 |
| Planned works, which should not change | -1 % | -11 to 8 |
| All but storms and fires | +7 % | 3 to 10 |

Overload is only 3 % of all outages. Most of the extra ones are equipment failures and other causes.

**4. Warm is not hot.** On dry days in general, 5 degrees more do nothing we can see: -1.5 % (-3.7 to 0.4).

**5. It changes with the region.**

| Region | In dry heat waves | 95 % range |
|---|---|---|
| Southeast and Centre-West, 12° to 20° S | +11.8 % | 6.4 to 17.4 |
| Southeast, south of 20° S | +7.5 % | 1.3 to 12.5 |
| South | +9.6 % | -7.6 to 20.2 |
| North and Northeast | +1.4 % | -3.0 to 5.1 |

### What did not come out clean

- **A simpler count is weaker.** If we just divide wave days by other dry days of the same place, month and weekday, we get +4.0 %, with a range that includes zero (-1.4 to 10.1).
- **Our first try missed it.** With 2018 and 2019 only, and without looking at waves, we had concluded that heat alone did not matter.
- Seven days after a wave there are slightly fewer outages, -2.7 % (-5.6 to 0.3). It should be zero.

### Careful with the 2025 file

In the 2025 file of the regulator, **every line is there twice**: 19.4 million lines for 9.7 million outages. We checked that every count by area, day and type is even, and divided by two. If you use this file without doing so, 2025 looks like a year with twice the outages.

## How it works

1. **Places:** 300 areas of the grid, drawn from the areas that have the name of a single municipality and had 300 or more unplanned outages in 2018 and in 2019.
2. **Outages:** 5.7 million unplanned ones from 2018 to 2025, from the open data of the regulator, ANEEL.
3. **Weather:** daily maximum, rain and wind at the municipality, from NASA POWER.
4. **Comparison:** each place with itself in the same month, with rain, wind, weekday and holidays also counted. Dry means less than 1 mm on the day before, the day and the day after.
5. **Ranges:** whole weeks of the calendar are drawn again, because a heat wave covers many places at once.

Leaving out any one company, the result stays between +5.0 % and +6.9 %.

## Find what you need

| You want | Go to |
|---|---|
| Every number of this page | [`results/effects.csv`](results/effects.csv) |
| The full output, year by year | [`results/test.txt`](results/test.txt) |
| The 300 places | [`data/places.csv`](data/places.csv) |

## Reproduce

Put the yearly `.parquet` files from [ANEEL](https://dadosabertos.aneel.gov.br/dataset/interrupcoes-de-energia-eletrica-nas-redes-de-distribuicao) in `data/`, named `2018.parquet` to `2025.parquet` (about 1.9 GB).

```bash
pip install numpy pandas pyarrow matplotlib
for y in 2018 2019 2020 2021 2022 2023 2024 2025; do python code/s1_count.py $y; done
python code/s2_weather.py
python code/s3_test.py
python code/s4_figure.py
```

## What was known before

- Heat waves and outages have been linked before in the United States, for example in [Texas](https://doi.org/10.3390/su18126205).
- In Brazil we found reports about demand, storms and fires, but no measure like this one. We searched the web and Crossref on 1 January 2027.

## Limits

- Independent work, not peer reviewed.
- **This does not prove the cause.** Overload and the animals check point to heat and demand, but the satellite can miss a local storm.
- The split by cause, by region and by how hot were done after seeing the main result. Only the first line of the findings follows the rule written before.
- Outages are counted, not people or hours without power.
- The weather comes from a grid of about 50 km. It misses hot spots inside cities.
- Places with a municipality's name are not a sample of the big cities, where one municipality has many areas.
- 2026 is out, because the format of the data changed.

## Cite and reuse

See [`CITATION.cff`](CITATION.cff). Please also cite the data: [ANEEL open data](https://dadosabertos.aneel.gov.br/) and [NASA POWER](https://power.larc.nasa.gov/). The source files are not copied here. Code under the [MIT licence](LICENSE). This project is not connected to ANEEL or NASA.
