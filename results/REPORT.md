# World Predictor: Seldon scorecard

_Generated 2026-12-13 with model `timesfm-2.5`. Skill = 1 - MAE(model) / MAE(naive random walk); positive is better than naive. Coverage80 should be close to 0.80 for an honest forecaster. Brier scores the probability of going up (0.25 = coin flip, lower is better). See docs/METHODOLOGY.md._

## In plain English

- timesfm-2.5 beat the simple guess "tomorrow looks like today" in 4 of 5 areas: world news (20% less error), politics (24% less error), technology (36% less error), the weather (28% less error).
- Seldon, our own forecaster (crowd laws with timesfm-2.5 as one voter), won 1 of 5 areas (markets) against timesfm-2.5, with lower error on 66 of 179 series and higher on 113.
- Hari Seldon's bet held here: big aggregates such as indices and averages were easier to predict than single stocks or topics (25% vs 23% skill).
- In world news, its edge lasts up to about 28 days ahead.
- In politics, its edge lasts up to about 28 days ahead.
- In markets, it had no edge at any distance ahead.
- In technology, its edge lasts up to about 28 days ahead.
- In the weather, its edge lasts up to about 14 days ahead.
- When it gave 70% or more odds of a rise, the rise really happened 74% of the time (291 forecasts).

![Replay of past forecasts against what really happened](plots/replay.gif)

_Each frame is a forecast made in the past: the orange band is what the model expected, the dark dots are what really happened._

## Seldon vs timesfm-2.5: the duel

Seldon is this project's own forecaster (`src/psychohistory/seldon.py`): four laws of crowd behaviour (inertia, drift, momentum, reversion, on top of the weekly rhythm), a behavioural core, "no change" and Chronos-Bolt, each voter's weight learned per area from finished windows only. Since November 2026 TimesFM is not one of its voters, so Seldon is a second opinion, not a copy. It forecasts the same windows as TimesFM and is scored by the same code. A series is won by whichever had the lower average error there; an exact tie is a tie. Skill is against "no change" (positive is better); range skill scores the whole 80% range (pinball loss).

**The full Seldon** (crowd laws and TimesFM in one council)

| Area | Series | Seldon won | TimesFM won | Seldon's error vs TimesFM | Skill: TimesFM / Seldon | Range skill: TimesFM / Seldon | In 80% range: TimesFM / Seldon | Winner |
|---|---|---|---|---|---|---|---|---|
| Stock and value markets | 68 | 41 | 27 | -1% | -1% / -0% | +1% / +1% | 76% / 71% | Seldon |
| World events in the news | 19 | 3 | 16 | +4% | +20% / +14% | +23% / +19% | 75% / 75% | timesfm-2.5 |
| Political events | 17 | 4 | 13 | +5% | +24% / +19% | +24% / +21% | 78% / 77% | timesfm-2.5 |
| New technologies | 37 | 7 | 30 | +2% | +36% / +30% | +35% / +34% | 74% / 78% | timesfm-2.5 |
| Weather and the planet | 38 | 11 | 27 | +8% | +28% / +24% | +31% / +25% | 82% / 79% | timesfm-2.5 |
| **All areas** | 179 | 66 | 113 | +3% | +15% / +14% | +18% / +14% | 77% / 75% | timesfm-2.5 |

**The crowd laws alone** (`seldon-laws`, no TimesFM vote)

| Area | Series | Laws won | TimesFM won | Laws' error vs TimesFM | Skill: TimesFM / Laws | Range skill: TimesFM / Laws | In 80% range: TimesFM / Laws | Winner |
|---|---|---|---|---|---|---|---|---|
| Stock and value markets | 68 | 40 | 28 | -1% | -1% / -0% | +1% / +0% | 76% / 74% | Laws |
| World events in the news | 19 | 1 | 18 | +14% | +20% / +9% | +23% / +9% | 75% / 76% | timesfm-2.5 |
| Political events | 17 | 0 | 17 | +37% | +24% / +11% | +24% / +13% | 78% / 78% | timesfm-2.5 |
| New technologies | 37 | 2 | 35 | +29% | +36% / +19% | +35% / +22% | 74% / 73% | timesfm-2.5 |
| Weather and the planet | 38 | 0 | 38 | +50% | +28% / +5% | +31% / +7% | 82% / 77% | timesfm-2.5 |
| **All areas** | 179 | 43 | 136 | +21% | +15% / +4% | +18% / +6% | 77% / 75% | timesfm-2.5 |

## 1. Can the future be predicted?

![Skill by domain](plots/skill_by_domain.png)

- **World events in the news**: timesfm-2.5 beats the naive baseline (20% less error).
- **Political events**: timesfm-2.5 beats the naive baseline (24% less error).
- **Stock and value markets**: timesfm-2.5 about the same as the naive baseline.
- **New technologies**: timesfm-2.5 beats the naive baseline (36% less error).
- **Weather and the planet**: timesfm-2.5 beats the naive baseline (28% less error).

| domain   | model        |   series |   median_skill |   median_mase |   direction |   coverage80 |   brier |
|:---------|:-------------|---------:|---------------:|--------------:|------------:|-------------:|--------:|
| markets  | auto-ets     |       68 |         -0.000 |         3.973 |       0.453 |        0.785 |   0.254 |
| markets  | chronos-bolt |       68 |         -0.039 |         4.049 |       0.506 |        0.734 |   0.268 |
| markets  | drift        |       68 |         -0.008 |         3.992 |       0.488 |        0.676 |   0.263 |
| markets  | ensemble     |       68 |         -0.011 |         3.972 |       0.504 |        0.772 |   0.255 |
| markets  | mean         |       68 |         -0.793 |         7.076 |       0.518 |        0.528 |   0.357 |
| markets  | naive        |       68 |          0.000 |         3.979 |     nan     |        0.680 |   0.250 |
| markets  | radiant      |       68 |         -0.003 |         4.001 |       0.504 |        0.720 |   0.252 |
| markets  | radiant-core |       68 |          0.000 |         3.960 |       0.475 |        0.776 |   0.251 |
| markets  | seldon       |       68 |         -0.001 |         3.966 |       0.504 |        0.711 |   0.250 |
| markets  | seldon-laws  |       68 |         -0.003 |         3.985 |       0.512 |        0.744 |   0.251 |
| markets  | timesfm-2.5  |       68 |         -0.012 |         4.058 |       0.509 |        0.757 |   0.258 |
| news     | auto-ets     |       19 |         -0.006 |         1.903 |       0.575 |        0.888 |   0.242 |
| news     | chronos-bolt |       19 |          0.181 |         1.431 |       0.671 |        0.730 |   0.218 |
| news     | drift        |       19 |         -0.008 |         1.862 |       0.355 |        0.748 |   0.265 |
| news     | ensemble     |       19 |          0.136 |         1.519 |       0.649 |        0.849 |   0.220 |
| news     | mean         |       19 |          0.056 |         1.600 |       0.601 |        0.669 |   0.262 |
| news     | naive        |       19 |          0.000 |         1.847 |     nan     |        0.752 |   0.250 |
| news     | radiant      |       19 |          0.203 |         1.335 |       0.658 |        0.757 |   0.216 |
| news     | radiant-core |       19 |          0.026 |         1.816 |       0.637 |        0.786 |   0.236 |
| news     | seldon       |       19 |          0.144 |         1.413 |       0.671 |        0.747 |   0.219 |
| news     | seldon-laws  |       19 |          0.087 |         1.497 |       0.570 |        0.761 |   0.235 |
| news     | timesfm-2.5  |       19 |          0.204 |         1.338 |       0.658 |        0.751 |   0.216 |
| politics | auto-ets     |       17 |         -0.288 |         2.737 |       0.510 |        0.957 |   0.257 |
| politics | chronos-bolt |       17 |          0.215 |         1.545 |       0.627 |        0.754 |   0.210 |
| politics | drift        |       17 |         -0.007 |         1.903 |       0.402 |        0.762 |   0.256 |
| politics | ensemble     |       17 |          0.116 |         1.658 |       0.593 |        0.915 |   0.228 |
| politics | mean         |       17 |          0.128 |         1.654 |       0.623 |        0.706 |   0.238 |
| politics | naive        |       17 |          0.000 |         1.890 |     nan     |        0.766 |   0.250 |
| politics | radiant      |       17 |          0.244 |         1.485 |       0.647 |        0.786 |   0.211 |
| politics | radiant-core |       17 |          0.033 |         1.834 |       0.568 |        0.806 |   0.236 |
| politics | seldon       |       17 |          0.188 |         1.514 |       0.637 |        0.768 |   0.213 |
| politics | seldon-laws  |       17 |          0.112 |         1.686 |       0.613 |        0.782 |   0.231 |
| politics | timesfm-2.5  |       17 |          0.241 |         1.465 |       0.642 |        0.777 |   0.210 |
| tech     | auto-ets     |       37 |         -0.500 |         1.933 |       0.518 |        0.914 |   0.248 |
| tech     | bass         |        4 |         -1.038 |        60.712 |       0.333 |        0.104 |   0.566 |
| tech     | chronos-bolt |       37 |          0.314 |         0.656 |       0.692 |        0.779 |   0.200 |
| tech     | drift        |       37 |          0.011 |         1.035 |       0.549 |        0.816 |   0.233 |
| tech     | ensemble     |       37 |          0.127 |         0.996 |       0.595 |        0.913 |   0.223 |
| tech     | mean         |       37 |          0.049 |         1.064 |       0.592 |        0.634 |   0.282 |
| tech     | naive        |       37 |          0.000 |         1.047 |     nan     |        0.816 |   0.264 |
| tech     | radiant      |       37 |          0.350 |         0.638 |       0.710 |        0.770 |   0.188 |
| tech     | radiant-core |       37 |          0.025 |         1.009 |       0.616 |        0.704 |   0.237 |
| tech     | seldon       |       37 |          0.303 |         0.663 |       0.690 |        0.782 |   0.204 |
| tech     | seldon-laws  |       37 |          0.195 |         0.795 |       0.652 |        0.730 |   0.222 |
| tech     | timesfm-2.5  |       37 |          0.359 |         0.644 |       0.699 |        0.745 |   0.193 |
| weather  | auto-ets     |       38 |          0.028 |         1.374 |       0.658 |        0.895 |   0.241 |
| weather  | chronos-bolt |       38 |          0.251 |         1.143 |       0.762 |        0.774 |   0.215 |
| weather  | drift        |       38 |         -0.007 |         1.573 |       0.310 |        0.775 |   0.265 |
| weather  | ensemble     |       38 |          0.235 |         1.158 |       0.760 |        0.884 |   0.202 |
| weather  | mean         |       38 |         -0.132 |         1.625 |       0.579 |        0.685 |   0.311 |
| weather  | naive        |       38 |          0.000 |         1.561 |     nan     |        0.782 |   0.240 |
| weather  | radiant      |       38 |          0.275 |         1.121 |       0.767 |        0.824 |   0.201 |
| weather  | radiant-core |       38 |          0.000 |         1.548 |       0.652 |        0.906 |   0.242 |
| weather  | seldon       |       38 |          0.240 |         1.165 |       0.749 |        0.791 |   0.224 |
| weather  | seldon-laws  |       38 |          0.054 |         1.412 |       0.646 |        0.775 |   0.249 |
| weather  | timesfm-2.5  |       38 |          0.283 |         1.115 |       0.762 |        0.818 |   0.198 |

## 2. Seldon's law of large numbers: aggregates vs individuals

Psychohistory only claims to work for very large populations. If that holds here, aggregate series (indices, composites, world totals) should show higher skill and lower MASE than individual ones.

| domain   | scale      | model       |   series |   median_skill |   median_mase |
|:---------|:-----------|:------------|---------:|---------------:|--------------:|
| markets  | aggregate  | timesfm-2.5 |        9 |         -0.064 |         3.979 |
| markets  | individual | timesfm-2.5 |       59 |         -0.006 |         4.357 |
| news     | aggregate  | timesfm-2.5 |        1 |          0.133 |         1.420 |
| news     | individual | timesfm-2.5 |       18 |          0.224 |         1.321 |
| politics | aggregate  | timesfm-2.5 |        1 |          0.249 |         1.769 |
| politics | individual | timesfm-2.5 |       16 |          0.230 |         1.414 |
| tech     | aggregate  | timesfm-2.5 |        5 |          0.460 |         8.692 |
| tech     | individual | timesfm-2.5 |       32 |          0.324 |         0.638 |
| weather  | aggregate  | timesfm-2.5 |        4 |          0.300 |         2.112 |
| weather  | individual | timesfm-2.5 |       34 |          0.278 |         1.087 |

## 3. Seldon crises: what the model did not see coming

Backtest windows where most actual values fell outside the model's 80% band.

| series_id      | domain   | origin     |   coverage80 |    mase |
|:---------------|:---------|:-----------|-------------:|--------:|
| adoption_solar | tech     | 2010-01-01 |        0.000 | 155.972 |
| adoption_solar | tech     | 2007-01-01 |        0.000 | 150.231 |
| adoption_solar | tech     | 1989-01-01 |        0.000 | 108.537 |
| adoption_wind  | tech     | 1989-01-01 |        0.000 |  87.285 |
| adoption_solar | tech     | 2013-01-01 |        0.000 |  82.032 |
| adoption_solar | tech     | 2004-01-01 |        0.000 |  70.178 |
| space_launches | tech     | 2019-01-01 |        0.000 |  56.721 |
| xom            | markets  | 2026-10-30 |        0.000 |  17.222 |
| space_launches | tech     | 2016-01-01 |        0.000 |  16.455 |
| oil_brent      | markets  | 2026-10-30 |        0.000 |  14.977 |
| cotton         | markets  | 2026-09-01 |        0.000 |  11.543 |
| brk            | markets  | 2026-10-30 |        0.000 |  11.531 |
| coffee         | markets  | 2026-09-01 |        0.000 |   8.629 |
| wiki_ai        | tech     | 2026-09-08 |        0.000 |   5.734 |
| space_launches | tech     | 2013-01-01 |        0.000 |   3.874 |

## 4. Prediction ledger (true out-of-sample test)

![Time Vault track record](plots/track_record.png)

_Predictions are sealed with a date before the future happens and opened when it arrives. The left line should settle near 80%; the right line should sit below the coin-flip line._

| domain   | model        |   series |   predictions |   median_skill |   direction |   coverage80 |   brier |
|:---------|:-------------|---------:|--------------:|---------------:|------------:|-------------:|--------:|
| markets  | auto-ets     |       93 |          7579 |         -0.000 |       0.481 |        0.773 |   0.253 |
| markets  | chronos-bolt |       93 |          7579 |         -0.023 |       0.513 |        0.805 |   0.261 |
| markets  | ensemble     |       93 |          7579 |         -0.007 |       0.509 |        0.815 |   0.252 |
| markets  | radiant      |       93 |          6047 |         -0.004 |       0.496 |        0.812 |   0.250 |
| markets  | radiant-core |       93 |          6047 |          0.001 |       0.519 |        0.762 |   0.249 |
| markets  | seldon       |       93 |          6047 |         -0.000 |       0.498 |        0.741 |   0.252 |
| markets  | seldon-laws  |       93 |          7061 |         -0.016 |       0.401 |        0.760 |   0.260 |
| markets  | timesfm-2.5  |       93 |          7579 |         -0.000 |       0.520 |        0.804 |   0.253 |
| news     | auto-ets     |       22 |          3132 |          0.122 |       0.634 |        0.677 |   0.199 |
| news     | chronos-bolt |       22 |          3132 |          0.363 |       0.755 |        0.608 |   0.158 |
| news     | ensemble     |       22 |          3132 |          0.279 |       0.760 |        0.657 |   0.157 |
| news     | radiant      |       22 |          2430 |          0.353 |       0.754 |        0.572 |   0.157 |
| news     | radiant-core |       22 |          2430 |          0.015 |       0.725 |        0.528 |   0.240 |
| news     | seldon       |       22 |          2430 |          0.359 |       0.765 |        0.624 |   0.155 |
| news     | seldon-laws  |       22 |          2934 |          0.176 |       0.760 |        0.506 |   0.177 |
| news     | timesfm-2.5  |       22 |          3132 |          0.360 |       0.753 |        0.573 |   0.158 |
| politics | auto-ets     |       18 |          1790 |         -0.021 |       0.650 |        0.834 |   0.233 |
| politics | chronos-bolt |       18 |          1790 |          0.295 |       0.769 |        0.689 |   0.191 |
| politics | ensemble     |       18 |          1790 |          0.147 |       0.733 |        0.755 |   0.196 |
| politics | radiant      |       18 |          1790 |          0.257 |       0.749 |        0.687 |   0.196 |
| politics | radiant-core |       18 |          1790 |          0.008 |       0.652 |        0.688 |   0.243 |
| politics | seldon       |       18 |          1790 |          0.299 |       0.767 |        0.689 |   0.190 |
| politics | seldon-laws  |       18 |          1790 |          0.094 |       0.741 |        0.609 |   0.209 |
| politics | timesfm-2.5  |       18 |          1790 |          0.256 |       0.750 |        0.696 |   0.196 |
| tech     | auto-ets     |       38 |          6305 |         -0.013 |       0.614 |        0.910 |   0.226 |
| tech     | chronos-bolt |       38 |          6305 |          0.302 |       0.776 |        0.776 |   0.149 |
| tech     | ensemble     |       38 |          6305 |          0.231 |       0.755 |        0.894 |   0.156 |
| tech     | radiant      |       38 |          4961 |          0.278 |       0.798 |        0.733 |   0.139 |
| tech     | radiant-core |       38 |          4961 |          0.014 |       0.704 |        0.674 |   0.240 |
| tech     | seldon       |       38 |          4961 |          0.302 |       0.779 |        0.780 |   0.147 |
| tech     | seldon-laws  |       38 |          5857 |          0.249 |       0.738 |        0.738 |   0.162 |
| tech     | timesfm-2.5  |       38 |          6305 |          0.278 |       0.796 |        0.721 |   0.141 |
| weather  | auto-ets     |       43 |          3629 |          0.032 |       0.720 |        0.888 |   0.233 |
| weather  | chronos-bolt |       43 |          3629 |          0.278 |       0.768 |        0.774 |   0.221 |
| weather  | ensemble     |       43 |          3629 |          0.215 |       0.799 |        0.868 |   0.204 |
| weather  | radiant      |       43 |          3629 |          0.292 |       0.779 |        0.803 |   0.198 |
| weather  | radiant-core |       43 |          3629 |          0.000 |       0.694 |        0.877 |   0.243 |
| weather  | seldon       |       43 |          3629 |          0.278 |       0.768 |        0.776 |   0.221 |
| weather  | seldon-laws  |       43 |          3629 |          0.045 |       0.703 |        0.747 |   0.256 |
| weather  | timesfm-2.5  |       43 |          3629 |          0.292 |       0.778 |        0.802 |   0.197 |

## 5. How far ahead can it see?

Median skill versus the naive baseline by how many steps ahead the forecast is (days for news and tech attention, trading days for markets; yearly adoption series are too short for this and are left out). Where skill drops to zero is the limit of the model's foresight in that domain.

![Skill by step](plots/skill_by_step.png)

| domain   |   1 step |    2-5 |   6-10 |   11-20 |     21+ |
|:---------|---------:|-------:|-------:|--------:|--------:|
| markets  |   -0.013 | -0.011 | -0.024 |  -0.014 |  -0.008 |
| news     |    0.107 |  0.248 |  0.190 |   0.168 |   0.213 |
| politics |    0.082 |  0.158 |  0.270 |   0.302 |   0.261 |
| tech     |    0.167 |  0.444 |  0.232 |   0.315 |   0.284 |
| weather  |    0.114 |  0.240 |  0.275 |   0.308 | nan     |

## 6. Are its odds honest?

Backtest forecasts grouped by the chance they gave of the series ending higher. `said` is the average probability given, `happened` is how often it really went up. When the two match, the odds can be taken at face value.

| domain   | odds given   |   forecasts |   said |   happened |
|:---------|:-------------|------------:|-------:|-----------:|
| markets  | 0%-20%       |           1 |  0.132 |      0.000 |
| markets  | 20%-40%      |          69 |  0.362 |      0.580 |
| markets  | 40%-60%      |         649 |  0.495 |      0.492 |
| markets  | 60%-80%      |          95 |  0.650 |      0.421 |
| markets  | 80%-100%     |           2 |  0.815 |      0.000 |
| news     | 0%-20%       |          43 |  0.109 |      0.186 |
| news     | 20%-40%      |          71 |  0.307 |      0.479 |
| news     | 40%-60%      |          45 |  0.496 |      0.600 |
| news     | 60%-80%      |          49 |  0.680 |      0.755 |
| news     | 80%-100%     |          20 |  0.881 |      0.850 |
| politics | 0%-20%       |          38 |  0.107 |      0.184 |
| politics | 20%-40%      |          55 |  0.315 |      0.436 |
| politics | 40%-60%      |          49 |  0.504 |      0.490 |
| politics | 60%-80%      |          48 |  0.695 |      0.729 |
| politics | 80%-100%     |          14 |  0.859 |      0.857 |
| tech     | 0%-20%       |          54 |  0.121 |      0.148 |
| tech     | 20%-40%      |         109 |  0.312 |      0.266 |
| tech     | 40%-60%      |          81 |  0.507 |      0.531 |
| tech     | 60%-80%      |         108 |  0.690 |      0.593 |
| tech     | 80%-100%     |          81 |  0.886 |      0.827 |
| weather  | 0%-20%       |         112 |  0.088 |      0.089 |
| weather  | 20%-40%      |          83 |  0.303 |      0.337 |
| weather  | 40%-60%      |         154 |  0.516 |      0.481 |
| weather  | 60%-80%      |          57 |  0.690 |      0.632 |
| weather  | 80%-100%     |          50 |  0.900 |      0.740 |

## 7. Every series

| series_id                | domain   | scale      | model       |      mae |   mase |   smape |   direction |   coverage80 |   pinball |   brier |   skill |   prob_skill |
|:-------------------------|:---------|:-----------|:------------|---------:|-------:|--------:|------------:|-------------:|----------:|--------:|--------:|-------------:|
| aapl                     | markets  | individual | timesfm-2.5 |   11.539 |  4.876 |   0.039 |       0.500 |        0.726 |     1.869 |   0.236 |   0.002 |        0.002 |
| adbe                     | markets  | individual | timesfm-2.5 |   22.195 |  3.355 |   0.083 |       0.583 |        0.694 |     1.290 |   0.252 |  -0.006 |       -0.033 |
| adoption_internet        | tech     | aggregate  | timesfm-2.5 |    2.341 |  0.774 |   0.032 |       1.000 |        1.000 |     0.260 |   0.002 |   0.460 |        0.526 |
| adoption_solar           | tech     | aggregate  | timesfm-2.5 |    0.254 | 64.139 |   0.421 |       0.750 |        0.417 |    27.337 |   0.197 |   0.441 |        0.282 |
| adoption_wind            | tech     | aggregate  | timesfm-2.5 |    0.165 | 31.187 |   0.249 |       0.833 |        0.694 |    12.482 |   0.124 |   0.646 |        0.416 |
| amd                      | markets  | individual | timesfm-2.5 |   40.263 | 10.493 |   0.108 |       0.667 |        0.798 |     4.322 |   0.235 |   0.003 |        0.080 |
| amzn                     | markets  | individual | timesfm-2.5 |   11.588 |  4.375 |   0.049 |       0.833 |        0.782 |     1.851 |   0.210 |   0.109 |        0.092 |
| audusd                   | markets  | individual | timesfm-2.5 |    0.010 |  3.205 |   0.015 |       0.333 |        0.774 |     1.274 |   0.270 |  -0.030 |       -0.048 |
| avgo                     | markets  | individual | timesfm-2.5 |   27.614 |  8.337 |   0.074 |       0.583 |        0.742 |     3.477 |   0.235 |   0.027 |        0.104 |
| ba                       | markets  | individual | timesfm-2.5 |   10.851 |  3.611 |   0.051 |       0.583 |        0.849 |     1.380 |   0.229 |  -0.001 |        0.012 |
| bitcoin                  | markets  | individual | timesfm-2.5 | 6373.551 |  5.004 |   0.087 |       0.500 |        0.756 |     2.020 |   0.266 |  -0.011 |        0.001 |
| brk                      | markets  | individual | timesfm-2.5 |   14.498 |  4.614 |   0.028 |       0.417 |        0.679 |     1.811 |   0.274 |  -0.017 |       -0.004 |
| cattle                   | markets  | individual | timesfm-2.5 |    6.195 |  4.926 |   0.027 |       0.583 |        0.786 |     1.877 |   0.273 |  -0.036 |        0.007 |
| cocoa                    | markets  | individual | timesfm-2.5 |  509.628 |  3.474 |   0.107 |       0.250 |        0.750 |     1.357 |   0.268 |  -0.054 |       -0.024 |
| coffee                   | markets  | individual | timesfm-2.5 |   20.354 |  4.380 |   0.064 |       0.583 |        0.738 |     1.690 |   0.247 |   0.026 |        0.069 |
| copper                   | markets  | individual | timesfm-2.5 |    0.237 |  4.357 |   0.039 |       0.250 |        0.813 |     1.695 |   0.271 |  -0.037 |       -0.016 |
| corn                     | markets  | individual | timesfm-2.5 |   14.752 |  2.590 |   0.032 |       0.667 |        0.833 |     1.025 |   0.247 |   0.007 |        0.009 |
| cost                     | markets  | individual | timesfm-2.5 |   36.014 |  5.164 |   0.039 |       0.250 |        0.635 |     2.083 |   0.269 |  -0.040 |       -0.027 |
| cotton                   | markets  | individual | timesfm-2.5 |    4.006 |  3.916 |   0.052 |       0.333 |        0.635 |     1.518 |   0.270 |  -0.051 |       -0.016 |
| crm                      | markets  | individual | timesfm-2.5 |   17.058 |  4.701 |   0.082 |       0.667 |        0.687 |     1.865 |   0.247 |   0.006 |       -0.003 |
| dax                      | markets  | aggregate  | timesfm-2.5 |  441.813 |  3.200 |   0.018 |       0.583 |        0.877 |     1.223 |   0.242 |  -0.052 |       -0.071 |
| dis                      | markets  | individual | timesfm-2.5 |    5.168 |  4.062 |   0.049 |       0.667 |        0.687 |     1.579 |   0.252 |  -0.073 |       -0.105 |
| ethereum                 | markets  | individual | timesfm-2.5 |  260.018 |  3.868 |   0.115 |       0.583 |        0.726 |     1.589 |   0.233 |  -0.001 |        0.010 |
| eurusd                   | markets  | individual | timesfm-2.5 |    0.009 |  2.390 |   0.008 |       0.750 |        0.829 |     0.964 |   0.232 |   0.045 |        0.011 |
| ftse                     | markets  | aggregate  | timesfm-2.5 |  173.846 |  3.979 |   0.017 |       0.667 |        0.798 |     1.536 |   0.248 |  -0.064 |       -0.069 |
| gbpusd                   | markets  | individual | timesfm-2.5 |    0.012 |  2.362 |   0.009 |       0.500 |        0.869 |     0.895 |   0.244 |   0.014 |        0.018 |
| gold                     | markets  | individual | timesfm-2.5 |  192.842 |  8.217 |   0.043 |       0.667 |        0.762 |     3.319 |   0.233 |   0.019 |        0.097 |
| googl                    | markets  | individual | timesfm-2.5 |   15.293 |  6.363 |   0.046 |       0.417 |        0.810 |     2.583 |   0.259 |  -0.031 |       -0.006 |
| hsi                      | markets  | aggregate  | timesfm-2.5 |  752.488 |  3.144 |   0.030 |       0.417 |        0.722 |     1.219 |   0.248 |   0.005 |        0.012 |
| intc                     | markets  | individual | timesfm-2.5 |   12.691 | 14.433 |   0.157 |       0.333 |        0.742 |     5.591 |   0.275 |  -0.044 |        0.124 |
| jpm                      | markets  | individual | timesfm-2.5 |    9.918 |  4.800 |   0.031 |       0.583 |        0.702 |     1.854 |   0.230 |   0.037 |        0.058 |
| ko                       | markets  | individual | timesfm-2.5 |    2.593 |  5.655 |   0.032 |       0.417 |        0.710 |     2.168 |   0.321 |  -0.118 |       -0.092 |
| lly                      | markets  | individual | timesfm-2.5 |   50.147 |  5.071 |   0.046 |       0.500 |        0.810 |     2.093 |   0.278 |  -0.059 |       -0.065 |
| mcd                      | markets  | individual | timesfm-2.5 |    8.924 |  4.112 |   0.032 |       0.583 |        0.762 |     1.596 |   0.246 |   0.038 |        0.041 |
| meta                     | markets  | individual | timesfm-2.5 |   39.459 |  5.516 |   0.062 |       0.500 |        0.794 |     2.217 |   0.254 |  -0.010 |        0.026 |
| msci_world               | markets  | aggregate  | timesfm-2.5 |    3.924 |  4.011 |   0.020 |       0.500 |        0.659 |     1.603 |   0.357 |  -0.128 |       -0.096 |
| msft                     | markets  | individual | timesfm-2.5 |   22.465 |  5.269 |   0.052 |       0.333 |        0.679 |     2.084 |   0.298 |  -0.129 |       -0.091 |
| nasdaq100                | markets  | aggregate  | timesfm-2.5 |  968.368 |  5.350 |   0.035 |       0.500 |        0.663 |     2.103 |   0.302 |  -0.110 |       -0.064 |
| natgas                   | markets  | individual | timesfm-2.5 |    0.360 |  2.491 |   0.098 |       0.500 |        0.829 |     0.992 |   0.262 |  -0.038 |        0.039 |
| news_ai                  | news     | individual | timesfm-2.5 |    0.315 |  1.539 |   0.125 |       0.417 |        0.759 |     0.593 |   0.332 |   0.247 |        0.272 |
| news_climate             | news     | individual | timesfm-2.5 |    0.131 |  1.012 |   0.161 |       0.750 |        0.780 |     0.392 |   0.187 |   0.060 |        0.119 |
| news_composite           | news     | aggregate  | timesfm-2.5 |    0.084 |  1.420 |   0.094 |       0.750 |        0.735 |     0.581 |   0.179 |   0.133 |        0.145 |
| news_cyber               | news     | individual | timesfm-2.5 |    0.032 |  1.304 |   0.504 |       0.583 |        0.693 |     0.566 |   0.239 |   0.288 |        0.320 |
| news_drought             | news     | individual | timesfm-2.5 |    0.132 |  1.975 |   0.179 |       0.667 |        0.768 |     0.825 |   0.212 |   0.204 |        0.229 |
| news_earthquake          | news     | individual | timesfm-2.5 |    0.251 |  1.402 |   0.292 |       0.583 |        0.780 |     0.606 |   0.278 |   0.359 |        0.376 |
| news_election            | news     | individual | timesfm-2.5 |    0.618 |  1.246 |   0.131 |       0.667 |        0.827 |     0.515 |   0.206 |   0.532 |        0.570 |
| news_energy              | news     | individual | timesfm-2.5 |    0.202 |  3.738 |   0.374 |       0.417 |        0.693 |     1.584 |   0.310 |   0.082 |        0.128 |
| news_floods              | news     | individual | timesfm-2.5 |    0.214 |  1.376 |   0.149 |       0.667 |        0.818 |     0.560 |   0.241 |   0.118 |        0.122 |
| news_heatwave            | news     | individual | timesfm-2.5 |    0.147 |  3.606 |   0.520 |       0.750 |        0.729 |     1.546 |   0.161 |   0.104 |        0.145 |
| news_housing             | news     | individual | timesfm-2.5 |    0.042 |  1.050 |   0.241 |       0.750 |        0.741 |     0.417 |   0.182 |   0.244 |        0.242 |
| news_inflation           | news     | individual | timesfm-2.5 |    0.331 |  1.087 |   0.168 |       0.667 |        0.744 |     0.426 |   0.224 |   0.319 |        0.306 |
| news_jobs                | news     | individual | timesfm-2.5 |    0.112 |  0.827 |   0.143 |       0.667 |        0.807 |     0.327 |   0.176 |   0.258 |        0.260 |
| news_pandemic            | news     | individual | timesfm-2.5 |    0.247 |  1.338 |   0.124 |       0.667 |        0.682 |     0.560 |   0.196 |   0.278 |        0.268 |
| news_protest             | news     | individual | timesfm-2.5 |    0.540 |  1.834 |   0.227 |       0.917 |        0.702 |     0.774 |   0.142 |   0.189 |        0.186 |
| news_shortage            | news     | individual | timesfm-2.5 |    0.187 |  1.229 |   0.113 |       0.833 |        0.738 |     0.513 |   0.149 |   0.350 |        0.310 |
| news_space               | news     | individual | timesfm-2.5 |    0.095 |  1.206 |   0.333 |       0.500 |        0.756 |     0.507 |   0.234 |   0.013 |        0.012 |
| news_war                 | news     | individual | timesfm-2.5 |    0.119 |  1.218 |   0.229 |       0.667 |        0.750 |     0.511 |   0.197 |   0.158 |        0.138 |
| news_wildfire            | news     | individual | timesfm-2.5 |    0.177 |  2.244 |   0.188 |       0.583 |        0.759 |     0.924 |   0.266 |   0.149 |        0.182 |
| nflx                     | markets  | individual | timesfm-2.5 |    5.455 |  5.424 |   0.064 |       0.417 |        0.841 |     2.000 |   0.265 |  -0.057 |       -0.024 |
| nikkei                   | markets  | aggregate  | timesfm-2.5 | 2636.740 |  6.899 |   0.043 |       0.583 |        0.698 |     2.584 |   0.250 |  -0.044 |        0.064 |
| nke                      | markets  | individual | timesfm-2.5 |    2.095 |  1.672 |   0.045 |       0.500 |        0.972 |     0.660 |   0.260 |  -0.018 |        0.084 |
| nvda                     | markets  | individual | timesfm-2.5 |   13.712 |  6.582 |   0.070 |       0.333 |        0.714 |     2.616 |   0.286 |  -0.054 |        0.003 |
| oil_brent                | markets  | individual | timesfm-2.5 |    9.494 |  6.811 |   0.104 |       0.417 |        0.639 |     2.715 |   0.270 |  -0.017 |        0.058 |
| oil_wti                  | markets  | individual | timesfm-2.5 |    7.866 |  5.521 |   0.093 |       0.333 |        0.675 |     2.218 |   0.269 |   0.017 |        0.082 |
| orcl                     | markets  | individual | timesfm-2.5 |   15.109 |  5.967 |   0.089 |       0.750 |        0.837 |     2.432 |   0.228 |   0.074 |        0.114 |
| palladium                | markets  | individual | timesfm-2.5 |   92.792 |  2.997 |   0.065 |       0.500 |        0.798 |     1.194 |   0.267 |  -0.022 |       -0.039 |
| pfe                      | markets  | individual | timesfm-2.5 |    0.892 |  2.877 |   0.034 |       0.417 |        0.837 |     1.111 |   0.254 |  -0.013 |        0.000 |
| platinum                 | markets  | individual | timesfm-2.5 |  118.393 |  6.097 |   0.063 |       0.583 |        0.794 |     2.644 |   0.246 |   0.004 |       -0.005 |
| politics_ceasefire       | politics | individual | timesfm-2.5 |    0.401 |  2.018 |   0.403 |       0.833 |        0.777 |     0.858 |   0.173 |   0.220 |        0.236 |
| politics_composite       | politics | aggregate  | timesfm-2.5 |    0.212 |  1.769 |   0.182 |       0.583 |        0.774 |     0.714 |   0.196 |   0.249 |        0.245 |
| politics_corruption      | politics | individual | timesfm-2.5 |    0.187 |  1.247 |   0.134 |       0.500 |        0.795 |     0.504 |   0.240 |   0.204 |        0.196 |
| politics_coup            | politics | individual | timesfm-2.5 |    0.082 |  0.797 |   0.223 |       0.667 |        0.711 |     0.327 |   0.205 |   0.489 |        0.513 |
| politics_debt            | politics | individual | timesfm-2.5 |    0.059 |  0.947 |   0.352 |       0.750 |        0.839 |     0.373 |   0.163 |   0.365 |        0.398 |
| politics_hostage         | politics | individual | timesfm-2.5 |    0.082 |  0.296 |   0.254 |       0.667 |        0.804 |     0.122 |   0.204 |   0.183 |        0.428 |
| politics_immigration     | politics | individual | timesfm-2.5 |    0.325 |  1.555 |   0.203 |       0.667 |        0.750 |     0.635 |   0.165 |   0.321 |        0.330 |
| politics_impeachment     | politics | individual | timesfm-2.5 |    0.077 |  0.974 |   0.281 |       0.417 |        0.804 |     0.404 |   0.334 |   0.241 |        0.228 |
| politics_nato            | politics | individual | timesfm-2.5 |    0.326 |  1.635 |   0.298 |       0.750 |        0.807 |     0.691 |   0.173 |   0.134 |        0.123 |
| politics_nuclear         | politics | individual | timesfm-2.5 |    0.175 |  1.908 |   0.453 |       0.583 |        0.774 |     0.784 |   0.208 |   0.188 |        0.202 |
| politics_referendum      | politics | individual | timesfm-2.5 |    0.119 |  1.523 |   0.291 |       0.833 |        0.762 |     0.628 |   0.209 |   0.320 |        0.337 |
| politics_resign          | politics | individual | timesfm-2.5 |    0.219 |  1.465 |   0.221 |       0.833 |        0.768 |     0.591 |   0.154 |   0.197 |        0.194 |
| politics_sanctions       | politics | individual | timesfm-2.5 |    0.263 |  1.575 |   0.210 |       0.667 |        0.807 |     0.609 |   0.199 |   0.267 |        0.292 |
| politics_strikes         | politics | individual | timesfm-2.5 |    0.039 |  1.119 |   0.514 |       0.500 |        0.735 |     0.462 |   0.262 |   0.150 |        0.186 |
| politics_summits         | politics | individual | timesfm-2.5 |    0.027 |  1.363 |   0.860 |       0.667 |        0.789 |     0.610 |   0.201 |   0.765 |        0.775 |
| politics_tariffs         | politics | individual | timesfm-2.5 |    0.377 |  1.609 |   0.261 |       0.500 |        0.723 |     0.648 |   0.267 |   0.303 |        0.350 |
| politics_un              | politics | individual | timesfm-2.5 |    0.217 |  1.178 |   0.203 |       0.500 |        0.795 |     0.495 |   0.216 |   0.152 |        0.192 |
| quakes_m45               | weather  | aggregate  | timesfm-2.5 |    7.576 |  0.937 |   0.317 |       0.500 |        0.732 |     0.379 |   0.237 |   0.149 |        0.138 |
| rain_berlin              | weather  | individual | timesfm-2.5 |    1.488 |  0.697 |   1.662 |       1.000 |        0.839 |     0.299 |   0.212 |   0.242 |        0.314 |
| rain_cape_town           | weather  | individual | timesfm-2.5 |    1.316 |  0.530 |   1.870 |       0.800 |        0.851 |     0.260 |   0.382 |   0.096 |        0.098 |
| rain_dubai               | weather  | individual | timesfm-2.5 |    0.046 |  0.052 |   1.997 |       1.000 |        0.958 |     0.030 |   0.249 |   0.882 |        0.863 |
| rain_lagos               | weather  | individual | timesfm-2.5 |    4.540 |  1.073 |   0.827 |       0.818 |        0.851 |     0.430 |   0.132 |   0.413 |        0.445 |
| rain_london              | weather  | individual | timesfm-2.5 |    1.605 |  0.638 |   1.705 |       0.875 |        0.857 |     0.288 |   0.191 |   0.694 |        0.710 |
| rain_los_angeles         | weather  | individual | timesfm-2.5 |    1.473 |  0.800 |   1.969 |       0.667 |        0.833 |     0.396 |   0.373 |   0.209 |        0.206 |
| rain_mexico_city         | weather  | individual | timesfm-2.5 |    4.591 |  1.627 |   0.920 |       0.583 |        0.815 |     0.644 |   0.197 |   0.387 |        0.454 |
| rain_mumbai              | weather  | individual | timesfm-2.5 |    8.566 |  2.130 |   1.108 |       0.909 |        0.875 |     0.903 |   0.111 |   0.291 |        0.361 |
| rain_new_delhi           | weather  | individual | timesfm-2.5 |    3.907 |  1.539 |   1.379 |       0.857 |        0.821 |     0.689 |   0.330 |   0.122 |        0.182 |
| rain_new_york            | weather  | individual | timesfm-2.5 |    4.720 |  0.930 |   1.674 |       0.875 |        0.810 |     0.421 |   0.253 |   0.031 |        0.065 |
| rain_paris               | weather  | individual | timesfm-2.5 |    1.433 |  0.437 |   1.684 |       0.889 |        0.893 |     0.206 |   0.204 |   0.435 |        0.466 |
| rain_sao_paulo           | weather  | individual | timesfm-2.5 |    4.544 |  1.142 |   1.568 |       0.500 |        0.798 |     0.476 |   0.291 |   0.260 |        0.309 |
| rain_seoul               | weather  | individual | timesfm-2.5 |    5.199 |  1.029 |   1.601 |       0.900 |        0.839 |     0.453 |   0.187 |   0.343 |        0.389 |
| rain_singapore           | weather  | individual | timesfm-2.5 |    5.407 |  0.722 |   0.961 |       0.833 |        0.863 |     0.290 |   0.129 |   0.294 |        0.332 |
| rain_sydney              | weather  | individual | timesfm-2.5 |    2.008 |  0.540 |   1.506 |       0.700 |        0.875 |     0.233 |   0.223 |   0.487 |        0.510 |
| rain_tokyo               | weather  | individual | timesfm-2.5 |    8.237 |  1.316 |   1.498 |       0.667 |        0.780 |     0.590 |   0.207 |   0.403 |        0.420 |
| rain_toronto             | weather  | individual | timesfm-2.5 |    2.295 |  0.626 |   1.587 |       0.889 |        0.833 |     0.294 |   0.204 |   0.243 |        0.239 |
| silver                   | markets  | individual | timesfm-2.5 |    5.661 |  9.856 |   0.082 |       0.583 |        0.810 |     3.984 |   0.238 |   0.018 |        0.126 |
| solana                   | markets  | individual | timesfm-2.5 |   11.979 |  2.741 |   0.125 |       0.500 |        0.693 |     1.098 |   0.248 |   0.004 |        0.026 |
| soybeans                 | markets  | individual | timesfm-2.5 |   32.079 |  2.615 |   0.028 |       0.667 |        0.762 |     1.054 |   0.215 |   0.012 |        0.015 |
| sp500                    | markets  | aggregate  | timesfm-2.5 |  153.415 |  4.054 |   0.021 |       0.583 |        0.639 |     1.640 |   0.296 |  -0.123 |       -0.098 |
| space_launches           | tech     | aggregate  | timesfm-2.5 |  218.395 |  8.692 |   0.333 |       0.250 |        0.556 |     3.938 |   0.353 |   0.026 |        0.045 |
| sugar                    | markets  | individual | timesfm-2.5 |    0.745 |  2.842 |   0.046 |       0.333 |        0.730 |     1.156 |   0.273 |   0.009 |        0.018 |
| tech_composite           | tech     | aggregate  | timesfm-2.5 |    0.066 |  0.642 |   0.083 |       0.667 |        0.717 |     0.258 |   0.153 |   0.500 |        0.505 |
| tlt                      | markets  | individual | timesfm-2.5 |    1.248 |  1.839 |   0.015 |       0.333 |        0.722 |     0.720 |   0.292 |  -0.032 |        0.033 |
| tsla                     | markets  | individual | timesfm-2.5 |   21.627 |  2.881 |   0.055 |       0.667 |        0.869 |     1.150 |   0.251 |   0.018 |       -0.003 |
| unh                      | markets  | individual | timesfm-2.5 |   21.479 |  3.883 |   0.062 |       0.417 |        0.726 |     1.551 |   0.261 |  -0.086 |       -0.067 |
| us10y                    | markets  | aggregate  | timesfm-2.5 |    0.120 |  2.410 |   0.027 |       0.167 |        0.726 |     0.940 |   0.316 |  -0.095 |       -0.076 |
| usdbrl                   | markets  | individual | timesfm-2.5 |    0.100 |  3.042 |   0.019 |       0.583 |        0.706 |     1.188 |   0.247 |  -0.048 |       -0.033 |
| usdcad                   | markets  | individual | timesfm-2.5 |    0.015 |  4.009 |   0.011 |       0.500 |        0.635 |     1.526 |   0.242 |   0.021 |       -0.005 |
| usdchf                   | markets  | individual | timesfm-2.5 |    0.009 |  2.561 |   0.011 |       0.583 |        0.806 |     1.000 |   0.248 |   0.016 |        0.009 |
| usdinr                   | markets  | individual | timesfm-2.5 |    0.895 |  5.496 |   0.010 |       0.667 |        0.734 |     2.122 |   0.230 |   0.035 |        0.093 |
| usdjpy                   | markets  | individual | timesfm-2.5 |    1.212 |  1.761 |   0.008 |       0.667 |        0.960 |     0.734 |   0.230 |   0.098 |        0.100 |
| usdkrw                   | markets  | individual | timesfm-2.5 |   21.181 |  3.213 |   0.015 |       0.500 |        0.774 |     1.301 |   0.250 |  -0.055 |       -0.064 |
| usdmxn                   | markets  | individual | timesfm-2.5 |    0.261 |  2.819 |   0.015 |       0.500 |        0.782 |     1.119 |   0.266 |  -0.068 |       -0.069 |
| visa                     | markets  | individual | timesfm-2.5 |   12.398 |  4.897 |   0.036 |       0.417 |        0.758 |     1.928 |   0.291 |  -0.029 |       -0.008 |
| vix                      | markets  | aggregate  | timesfm-2.5 |    2.431 |  2.352 |   0.124 |       0.583 |        0.813 |     0.906 |   0.208 |   0.014 |        0.073 |
| weather_arctic_ice       | weather  | aggregate  | timesfm-2.5 |    0.139 |  1.979 |   0.020 |       1.000 |        0.768 |     0.812 |   0.009 |   0.720 |        0.673 |
| weather_berlin           | weather  | individual | timesfm-2.5 |    3.564 |  1.547 |   0.243 |       0.833 |        0.780 |     0.597 |   0.120 |   0.316 |        0.332 |
| weather_cape_town        | weather  | individual | timesfm-2.5 |    2.985 |  1.102 |   0.143 |       0.727 |        0.768 |     0.438 |   0.246 |   0.316 |        0.309 |
| weather_dubai            | weather  | individual | timesfm-2.5 |    1.588 |  0.975 |   0.042 |       0.750 |        0.833 |     0.374 |   0.167 |   0.264 |        0.291 |
| weather_lagos            | weather  | individual | timesfm-2.5 |    0.618 |  0.807 |   0.021 |       0.818 |        0.839 |     0.321 |   0.148 |   0.316 |        0.317 |
| weather_london           | weather  | individual | timesfm-2.5 |    3.141 |  1.638 |   0.162 |       0.583 |        0.738 |     0.634 |   0.179 |   0.011 |        0.028 |
| weather_los_angeles      | weather  | individual | timesfm-2.5 |    3.017 |  1.735 |   0.103 |       0.636 |        0.762 |     0.665 |   0.177 |   0.251 |        0.262 |
| weather_mexico_city      | weather  | individual | timesfm-2.5 |    1.555 |  1.351 |   0.069 |       0.583 |        0.827 |     0.534 |   0.196 |   0.190 |        0.173 |
| weather_mumbai           | weather  | individual | timesfm-2.5 |    1.284 |  1.394 |   0.040 |       0.600 |        0.774 |     0.561 |   0.259 |  -0.036 |       -0.015 |
| weather_new_delhi        | weather  | individual | timesfm-2.5 |    1.859 |  1.507 |   0.058 |       0.833 |        0.827 |     0.595 |   0.116 |   0.295 |        0.320 |
| weather_new_york         | weather  | individual | timesfm-2.5 |    2.795 |  0.929 |   0.132 |       0.667 |        0.804 |     0.357 |   0.195 |   0.042 |        0.118 |
| weather_paris            | weather  | individual | timesfm-2.5 |    3.612 |  1.710 |   0.169 |       0.667 |        0.768 |     0.666 |   0.201 |   0.122 |        0.118 |
| weather_sao_paulo        | weather  | individual | timesfm-2.5 |    3.141 |  1.379 |   0.131 |       0.833 |        0.804 |     0.534 |   0.161 |   0.315 |        0.326 |
| weather_seoul            | weather  | individual | timesfm-2.5 |    2.743 |  1.128 |   0.159 |       0.750 |        0.750 |     0.431 |   0.234 |   0.308 |        0.314 |
| weather_singapore        | weather  | individual | timesfm-2.5 |    0.921 |  0.914 |   0.029 |       0.667 |        0.792 |     0.357 |   0.243 |   0.038 |        0.076 |
| weather_sydney           | weather  | individual | timesfm-2.5 |    2.588 |  1.131 |   0.118 |       0.583 |        0.845 |     0.433 |   0.193 |   0.225 |        0.262 |
| weather_tokyo            | weather  | individual | timesfm-2.5 |    3.046 |  1.343 |   0.120 |       0.750 |        0.726 |     0.518 |   0.148 |   0.137 |        0.157 |
| weather_toronto          | weather  | individual | timesfm-2.5 |    2.561 |  0.941 |   0.151 |       0.667 |        0.839 |     0.360 |   0.232 |   0.395 |        0.427 |
| weather_world_air        | weather  | aggregate  | timesfm-2.5 |    0.096 |  2.414 |   0.006 |       0.917 |        0.792 |     0.921 |   0.033 |   0.325 |        0.338 |
| weather_world_sea        | weather  | aggregate  | timesfm-2.5 |    0.015 |  2.246 |   0.001 |       0.833 |        0.911 |     0.917 |   0.155 |   0.276 |        0.254 |
| wheat                    | markets  | individual | timesfm-2.5 |   25.582 |  2.596 |   0.041 |       0.667 |        0.861 |     1.000 |   0.222 |   0.040 |        0.075 |
| wiki_6g                  | tech     | individual | timesfm-2.5 |  239.315 |  2.480 |   0.270 |       0.833 |        0.741 |     1.087 |   0.171 |   0.258 |        0.214 |
| wiki_agi                 | tech     | individual | timesfm-2.5 |  397.083 |  1.045 |   0.173 |       0.667 |        0.765 |     0.453 |   0.206 |   0.725 |        0.745 |
| wiki_ai                  | tech     | individual | timesfm-2.5 | 1803.010 |  1.345 |   0.138 |       0.583 |        0.699 |     0.575 |   0.192 |   0.665 |        0.676 |
| wiki_ar                  | tech     | individual | timesfm-2.5 |   59.687 |  0.502 |   0.123 |       0.667 |        0.699 |     0.202 |   0.198 |   0.434 |        0.445 |
| wiki_battery             | tech     | individual | timesfm-2.5 |  174.467 |  1.220 |   0.235 |       0.500 |        0.717 |     0.525 |   0.301 |   0.287 |        0.286 |
| wiki_carbon_capture      | tech     | individual | timesfm-2.5 |   36.632 |  0.360 |   0.154 |       0.750 |        0.732 |     0.144 |   0.173 |   0.508 |        0.541 |
| wiki_crispr              | tech     | individual | timesfm-2.5 |   94.144 |  0.635 |   0.128 |       0.833 |        0.652 |     0.260 |   0.153 |   0.398 |        0.369 |
| wiki_cultured_meat       | tech     | individual | timesfm-2.5 |   50.497 |  0.729 |   0.149 |       0.750 |        0.866 |     0.293 |   0.173 |   0.308 |        0.289 |
| wiki_desalination        | tech     | individual | timesfm-2.5 |  135.655 |  1.667 |   0.229 |       0.917 |        0.652 |     0.741 |   0.113 |   0.246 |        0.204 |
| wiki_drones              | tech     | individual | timesfm-2.5 |  136.970 |  0.803 |   0.102 |       0.583 |        0.798 |     0.341 |   0.232 |   0.259 |        0.237 |
| wiki_ev                  | tech     | individual | timesfm-2.5 |   40.115 |  0.456 |   0.100 |       0.727 |        0.810 |     0.185 |   0.158 |   0.413 |        0.423 |
| wiki_exoskeleton         | tech     | individual | timesfm-2.5 |   17.613 |  0.420 |   0.129 |       0.750 |        0.771 |     0.164 |   0.182 |   0.232 |        0.302 |
| wiki_fusion              | tech     | individual | timesfm-2.5 |   74.411 |  0.641 |   0.113 |       0.583 |        0.771 |     0.262 |   0.244 |   0.233 |        0.227 |
| wiki_gene_therapy        | tech     | individual | timesfm-2.5 |   27.112 |  0.480 |   0.156 |       0.417 |        0.744 |     0.191 |   0.271 |   0.267 |        0.336 |
| wiki_heat_pump           | tech     | individual | timesfm-2.5 |  132.125 |  1.007 |   0.185 |       0.833 |        0.714 |     0.439 |   0.123 |   0.377 |        0.335 |
| wiki_humanoid            | tech     | individual | timesfm-2.5 |   57.263 |  0.969 |   0.162 |       0.583 |        0.732 |     0.402 |   0.251 |   0.314 |        0.303 |
| wiki_hydrogen            | tech     | individual | timesfm-2.5 |   21.680 |  0.314 |   0.137 |       0.500 |        0.860 |     0.127 |   0.285 |   0.260 |        0.378 |
| wiki_llm                 | tech     | individual | timesfm-2.5 |  321.481 |  0.599 |   0.100 |       0.667 |        0.708 |     0.238 |   0.200 |   0.434 |        0.449 |
| wiki_microplastics       | tech     | individual | timesfm-2.5 |   41.326 |  0.477 |   0.134 |       0.727 |        0.774 |     0.196 |   0.152 |   0.359 |        0.377 |
| wiki_mrna                | tech     | individual | timesfm-2.5 |   62.151 |  0.735 |   0.214 |       0.750 |        0.777 |     0.301 |   0.194 |   0.277 |        0.282 |
| wiki_neuralink           | tech     | individual | timesfm-2.5 |  205.889 |  0.515 |   0.191 |       0.750 |        0.768 |     0.219 |   0.219 |   0.270 |        0.346 |
| wiki_perovskite          | tech     | individual | timesfm-2.5 |   28.637 |  0.510 |   0.178 |       0.750 |        0.798 |     0.204 |   0.191 |   0.448 |        0.450 |
| wiki_quantum             | tech     | individual | timesfm-2.5 |  346.372 |  0.880 |   0.126 |       0.583 |        0.798 |     0.392 |   0.261 |   0.193 |        0.186 |
| wiki_self_driving        | tech     | individual | timesfm-2.5 |   54.897 |  0.523 |   0.120 |       0.750 |        0.735 |     0.205 |   0.158 |   0.371 |        0.410 |
| wiki_semaglutide         | tech     | individual | timesfm-2.5 |  223.378 |  0.412 |   0.132 |       0.833 |        0.771 |     0.166 |   0.156 |   0.374 |        0.471 |
| wiki_smr                 | tech     | individual | timesfm-2.5 |   79.588 |  0.644 |   0.141 |       0.750 |        0.744 |     0.263 |   0.191 |   0.334 |        0.325 |
| wiki_solid_state_battery | tech     | individual | timesfm-2.5 |  174.467 |  1.220 |   0.235 |       0.500 |        0.717 |     0.525 |   0.301 |   0.287 |        0.286 |
| wiki_space_tourism       | tech     | individual | timesfm-2.5 |   37.578 |  0.634 |   0.190 |       0.750 |        0.768 |     0.277 |   0.206 |   0.197 |        0.230 |
| wiki_starship            | tech     | individual | timesfm-2.5 | 1017.311 |  1.101 |   0.304 |       0.667 |        0.696 |     0.498 |   0.232 |   0.093 |        0.065 |
| wiki_synthetic_diamond   | tech     | individual | timesfm-2.5 |   41.726 |  0.750 |   0.120 |       0.667 |        0.771 |     0.315 |   0.197 |   0.370 |        0.353 |
| wiki_vertical_farming    | tech     | individual | timesfm-2.5 |   21.913 |  0.524 |   0.133 |       0.909 |        0.812 |     0.214 |   0.096 |   0.495 |        0.498 |
| wiki_vr                  | tech     | individual | timesfm-2.5 |   46.090 |  0.402 |   0.083 |       0.833 |        0.810 |     0.157 |   0.118 |   0.405 |        0.469 |
| wmt                      | markets  | individual | timesfm-2.5 |    4.685 |  6.726 |   0.040 |       0.333 |        0.738 |     2.649 |   0.273 |   0.030 |        0.086 |
| xom                      | markets  | individual | timesfm-2.5 |    8.687 |  6.893 |   0.057 |       0.333 |        0.623 |     2.697 |   0.271 |  -0.043 |        0.023 |
| xrp                      | markets  | individual | timesfm-2.5 |    0.153 |  3.719 |   0.111 |       0.583 |        0.705 |     1.529 |   0.284 |  -0.003 |       -0.004 |

## 8. What the model expects next

![What the model expects next](plots/outlook.png)

Latest forecasts recorded in the ledger (made with data up to each series' last date). Changes are relative to the last observed value; the range is the 10%-90% band; "chance higher" is the model's probability that the value on the target date is above today's (scored later with the Brier score: 0 is perfect, 0.25 is a coin flip).

### World events in the news

| series          |   last | target date   | median   | chance higher   | range (10%-90%)   |
|:----------------|-------:|:--------------|:---------|:----------------|:------------------|
| news_ai         |  4.419 | 2027-01-07    | -16.9%   | 20%             | -35.6% to +10.1%  |
| news_climate    |  0.763 | 2027-01-07    | -7.1%    | 38%             | -33.6% to +34.3%  |
| news_composite  |  1.287 | 2027-01-03    | -33.8%   | 5%              | -41.8% to -19.4%  |
| news_crypto     |  0.274 | 2027-01-10    | +8.9%    | 60%             | -31.7% to +75.6%  |
| news_cyber      |  0.161 | 2027-01-07    | -58.0%   | 13%             | -80.5% to +10.8%  |
| news_drought    |  0.442 | 2027-01-07    | +2.0%    | 54%             | -21.8% to +39.1%  |
| news_earthquake |  0.362 | 2027-01-07    | +37.0%   | 85%             | -5.7% to +154.7%  |
| news_election   |  4.726 | 2027-01-10    | -23.0%   | 15%             | -39.4% to +6.3%   |
| news_energy     |  0.514 | 2027-01-03    | -44.1%   | 5%              | -65.9% to -3.2%   |
| news_famine     |  0.181 | 2027-01-07    | -32.4%   | 19%             | -59.5% to +25.8%  |
| news_floods     |  0.433 | 2027-01-06    | +45.0%   | 69%             | -62.2% to +244.5% |
| news_heatwave   |  0.1   | 2027-01-07    | -52.4%   | 19%             | -79.7% to +48.7%  |
| news_housing    |  0.12  | 2027-01-07    | +46.9%   | 86%             | -6.1% to +157.2%  |
| news_inflation  |  1.164 | 2027-01-10    | +29.1%   | 83%             | -8.4% to +80.2%   |
| news_jobs       |  1.164 | 2027-01-10    | -34.1%   | 5%              | -49.1% to -9.5%   |
| news_migration  |  0.411 | 2027-01-10    | +80.6%   | 95%             | +23.6% to +162.0% |
| news_outbreak   |  0.068 | 2027-01-10    | +84.8%   | 95%             | +2.1% to +247.6%  |
| news_pandemic   |  1.285 | 2027-01-07    | +22.4%   | 89%             | -0.6% to +50.7%   |
| news_protest    |  1.888 | 2027-01-07    | -10.6%   | 34%             | -31.8% to +37.3%  |
| news_shipping   |  0.068 | 2027-01-10    | -74.2%   | 5%              | -93.2% to -23.5%  |
| news_shortage   |  2.192 | 2027-01-10    | -15.4%   | 15%             | -32.5% to +3.5%   |
| news_space      |  0.181 | 2027-01-07    | +13.1%   | 64%             | -26.7% to +101.2% |
| news_strikes    |  7.62  | 2027-01-03    | -67.3%   | 5%              | -73.0% to -54.3%  |
| news_tourism    |  2.234 | 2027-01-06    | +14.5%   | 86%             | -2.1% to +36.5%   |
| news_volcano    |  0.068 | 2027-01-10    | +23.8%   | 63%             | -55.5% to +154.6% |
| news_war        |  1.541 | 2027-01-03    | -71.4%   | 5%              | -81.3% to -49.3%  |
| news_wildfire   |  0.959 | 2027-01-10    | -42.5%   | 5%              | -56.3% to -16.0%  |

![news_ai](plots/news_ai.png)
![news_climate](plots/news_climate.png)
![news_composite](plots/news_composite.png)
![news_crypto](plots/news_crypto.png)
![news_cyber](plots/news_cyber.png)
![news_drought](plots/news_drought.png)
![news_earthquake](plots/news_earthquake.png)
![news_election](plots/news_election.png)
![news_energy](plots/news_energy.png)
![news_famine](plots/news_famine.png)
![news_floods](plots/news_floods.png)
![news_heatwave](plots/news_heatwave.png)
![news_housing](plots/news_housing.png)
![news_inflation](plots/news_inflation.png)
![news_jobs](plots/news_jobs.png)
![news_migration](plots/news_migration.png)
![news_outbreak](plots/news_outbreak.png)
![news_pandemic](plots/news_pandemic.png)
![news_protest](plots/news_protest.png)
![news_shipping](plots/news_shipping.png)
![news_shortage](plots/news_shortage.png)
![news_space](plots/news_space.png)
![news_strikes](plots/news_strikes.png)
![news_tourism](plots/news_tourism.png)
![news_volcano](plots/news_volcano.png)
![news_war](plots/news_war.png)
![news_wildfire](plots/news_wildfire.png)

### Political events

| series               |   last | target date   | median   | chance higher   | range (10%-90%)    |
|:---------------------|-------:|:--------------|:---------|:----------------|:-------------------|
| politics_border      |  0     | 2027-01-07    | +inf%    | 86%             | -inf% to +inf%     |
| politics_ceasefire   |  0.362 | 2027-01-07    | +3.9%    | 53%             | -53.3% to +140.0%  |
| politics_composite   |  1.007 | 2027-01-03    | -16.1%   | 26%             | -34.7% to +24.0%   |
| politics_corruption  |  2.825 | 2027-01-03    | -48.7%   | 5%              | -58.4% to -31.1%   |
| politics_coup        |  0.241 | 2027-01-07    | +4.1%    | 55%             | -27.2% to +78.7%   |
| politics_debt        |  0.683 | 2027-01-07    | -72.9%   | 5%              | -87.5% to -29.9%   |
| politics_hostage     |  0.281 | 2027-01-07    | -17.9%   | 31%             | -49.2% to +53.7%   |
| politics_immigration |  1.417 | 2027-01-06    | -5.8%    | 40%             | -30.2% to +38.9%   |
| politics_impeachment |  0.683 | 2027-01-07    | -62.0%   | 5%              | -76.3% to -22.1%   |
| politics_nato        |  0.753 | 2027-01-10    | +8.2%    | 58%             | -34.5% to +100.7%  |
| politics_nuclear     |  0.803 | 2027-01-07    | -72.8%   | 5%              | -86.0% to -32.7%   |
| politics_referendum  |  0.361 | 2027-01-06    | -33.9%   | 20%             | -62.1% to +29.9%   |
| politics_resign      |  2.14  | 2027-01-03    | -58.3%   | 5%              | -69.3% to -28.5%   |
| politics_sanctions   |  1.386 | 2027-01-07    | -21.1%   | 21%             | -42.6% to +16.5%   |
| politics_strikes     |  0.036 | 2027-01-06    | +49.2%   | 71%             | -47.6% to +308.5%  |
| politics_summits     |  0.016 | 2027-01-01    | +67.9%   | 60%             | -169.1% to +779.2% |
| politics_tariffs     |  1.798 | 2027-01-03    | -45.3%   | 5%              | -60.3% to -6.8%    |
| politics_un          |  0.924 | 2027-01-07    | -7.2%    | 39%             | -31.4% to +41.1%   |

![politics_border](plots/politics_border.png)
![politics_ceasefire](plots/politics_ceasefire.png)
![politics_composite](plots/politics_composite.png)
![politics_corruption](plots/politics_corruption.png)
![politics_coup](plots/politics_coup.png)
![politics_debt](plots/politics_debt.png)
![politics_hostage](plots/politics_hostage.png)
![politics_immigration](plots/politics_immigration.png)
![politics_impeachment](plots/politics_impeachment.png)
![politics_nato](plots/politics_nato.png)
![politics_nuclear](plots/politics_nuclear.png)
![politics_referendum](plots/politics_referendum.png)
![politics_resign](plots/politics_resign.png)
![politics_sanctions](plots/politics_sanctions.png)
![politics_strikes](plots/politics_strikes.png)
![politics_summits](plots/politics_summits.png)
![politics_tariffs](plots/politics_tariffs.png)
![politics_un](plots/politics_un.png)

### Stock and value markets

| series       |      last | target date   | median   | chance higher   | range (10%-90%)   |
|:-------------|----------:|:--------------|:---------|:----------------|:------------------|
| aapl         |   338.65  | 2027-01-11    | +2.0%    | 62%             | -7.3% to +8.4%    |
| abnb         |   189.61  | 2027-01-11    | -1.0%    | 45%             | -13.0% to +9.5%   |
| adbe         |   207.89  | 2027-01-11    | +0.8%    | 53%             | -15.7% to +18.9%  |
| aluminum     |  2791     | 2027-01-11    | -0.1%    | 49%             | -7.9% to +9.7%    |
| amat         |   309.87  | 2027-01-11    | +0.5%    | 51%             | -18.8% to +29.1%  |
| amd          |   420.28  | 2027-01-11    | -1.8%    | 46%             | -22.3% to +31.7%  |
| amzn         |   252.39  | 2027-01-11    | +0.4%    | 52%             | -9.5% to +9.7%    |
| arm          |   156.95  | 2027-01-11    | +1.0%    | 52%             | -21.1% to +41.5%  |
| asml         |  1313.11  | 2027-01-11    | -1.1%    | 46%             | -16.3% to +18.0%  |
| audusd       |     0.653 | 2027-01-11    | +0.1%    | 51%             | -3.1% to +3.8%    |
| avgo         |   350.8   | 2027-01-11    | -1.8%    | 44%             | -18.3% to +18.3%  |
| ba           |   159.87  | 2027-01-11    | +1.5%    | 55%             | -12.7% to +17.8%  |
| bac          |    45.33  | 2027-01-11    | -1.1%    | 45%             | -12.9% to +10.6%  |
| bitcoin      | 48490.1   | 2027-01-10    | +4.3%    | 58%             | -19.9% to +34.4%  |
| brk          |   560.72  | 2027-01-11    | -0.9%    | 41%             | -6.6% to +6.1%    |
| cat          |   530     | 2027-01-11    | +0.0%    | 50%             | -19.7% to +23.6%  |
| cattle       |   219.375 | 2027-01-11    | +1.3%    | 62%             | -4.5% to +6.5%    |
| cocoa        |  5109     | 2027-01-11    | -2.0%    | 45%             | -18.9% to +19.1%  |
| coffee       |   277.2   | 2027-01-11    | -1.2%    | 45%             | -13.8% to +15.3%  |
| copper       |     5.464 | 2027-01-11    | -1.0%    | 45%             | -10.7% to +9.9%   |
| corn         |   444     | 2027-01-11    | +0.2%    | 52%             | -6.9% to +9.5%    |
| cost         |  1048.88  | 2027-01-11    | -0.9%    | 43%             | -9.2% to +7.0%    |
| cotton       |    92.23  | 2027-01-11    | +0.1%    | 50%             | -11.5% to +11.9%  |
| crm          |   164.55  | 2027-01-11    | -0.1%    | 50%             | -19.3% to +22.6%  |
| cvx          |   198.47  | 2027-01-11    | -0.8%    | 46%             | -13.4% to +9.4%   |
| dax          | 25315.6   | 2027-01-11    | +1.0%    | 61%             | -4.1% to +5.4%    |
| dis          |   131.7   | 2027-01-11    | -2.8%    | 33%             | -13.8% to +5.3%   |
| ethereum     |  1488.42  | 2027-01-10    | +2.5%    | 54%             | -23.6% to +48.6%  |
| eurusd       |     1.076 | 2027-01-11    | -0.4%    | 43%             | -2.9% to +2.7%    |
| ftse         | 10790.9   | 2027-01-11    | +1.2%    | 68%             | -2.4% to +4.2%    |
| gasoline     |     2.357 | 2027-01-11    | -0.7%    | 47%             | -12.2% to +13.7%  |
| gbpusd       |     1.292 | 2027-01-11    | +0.1%    | 52%             | -2.3% to +2.4%    |
| ge           |   346.19  | 2027-01-11    | +0.4%    | 52%             | -10.9% to +12.2%  |
| gold         |  3743.7   | 2027-01-11    | -0.8%    | 45%             | -8.9% to +9.1%    |
| googl        |   268.85  | 2027-01-11    | +0.8%    | 53%             | -13.9% to +15.8%  |
| hd           |   346.02  | 2027-01-11    | -1.0%    | 44%             | -9.9% to +8.0%    |
| heating_oil  |     3.219 | 2027-01-11    | -3.1%    | 40%             | -18.9% to +19.1%  |
| hsbc         |    78.45  | 2027-01-11    | -0.9%    | 44%             | -11.9% to +10.5%  |
| hsi          | 22227.4   | 2027-01-11    | +0.0%    | 50%             | -7.3% to +8.3%    |
| ibm          |   275.3   | 2027-01-11    | -2.8%    | 40%             | -17.2% to +12.3%  |
| intc         |    54.65  | 2027-01-11    | -1.8%    | 47%             | -25.1% to +41.6%  |
| jpm          |   302.9   | 2027-01-11    | +1.3%    | 57%             | -8.5% to +9.9%    |
| ko           |    94.18  | 2027-01-11    | -0.4%    | 46%             | -7.0% to +6.6%    |
| lean_hogs    |    61.425 | 2027-01-11    | -1.7%    | 45%             | -17.2% to +16.8%  |
| lly          |  1374.86  | 2027-01-11    | +0.3%    | 51%             | -10.6% to +9.8%   |
| lmt          |   610.34  | 2027-01-11    | -4.7%    | 29%             | -16.0% to +6.5%   |
| ma           |   661.33  | 2027-01-11    | +0.0%    | 50%             | -6.5% to +5.8%    |
| mcd          |   283.78  | 2027-01-11    | +0.2%    | 51%             | -6.9% to +7.0%    |
| meta         |   687.34  | 2027-01-11    | -1.9%    | 42%             | -15.5% to +11.9%  |
| mrk          |   139.17  | 2027-01-11    | +0.4%    | 52%             | -9.3% to +9.1%    |
| msci_world   |   192.16  | 2027-01-11    | +3.9%    | 78%             | -3.1% to +9.0%    |
| msft         |   439.91  | 2027-01-11    | -1.4%    | 44%             | -15.4% to +11.5%  |
| mu           |   756.75  | 2027-01-11    | +1.2%    | 52%             | -25.9% to +40.4%  |
| nasdaq100    | 26312.8   | 2027-01-11    | +2.8%    | 64%             | -8.1% to +11.7%   |
| natgas       |     3.971 | 2027-01-11    | +0.9%    | 52%             | -21.4% to +34.6%  |
| nflx         |    61.89  | 2027-01-11    | -1.4%    | 45%             | -15.7% to +15.4%  |
| nikkei       | 57564.6   | 2027-01-11    | +1.6%    | 58%             | -9.5% to +13.5%   |
| nke          |    34.16  | 2027-01-11    | -3.0%    | 40%             | -15.5% to +10.6%  |
| nvda         |   127.53  | 2027-01-11    | -3.3%    | 44%             | -31.5% to +29.1%  |
| nvo          |    40.67  | 2027-01-11    | +0.2%    | 51%             | -11.9% to +14.7%  |
| oats         |   366.75  | 2027-01-11    | -1.8%    | 42%             | -13.3% to +11.1%  |
| oil_brent    |    83.04  | 2027-01-11    | +2.2%    | 58%             | -12.5% to +19.9%  |
| oil_wti      |    77.2   | 2027-01-11    | +1.3%    | 55%             | -11.1% to +16.8%  |
| orange_juice |   129.5   | 2027-01-11    | +2.3%    | 61%             | -9.8% to +19.8%   |
| orcl         |    97.18  | 2027-01-11    | -0.3%    | 49%             | -19.2% to +25.3%  |
| palladium    |   909.4   | 2027-01-11    | -0.4%    | 48%             | -13.0% to +14.8%  |
| pep          |   133.97  | 2027-01-11    | -0.1%    | 49%             | -7.5% to +7.2%    |
| pfe          |    27.82  | 2027-01-11    | -0.1%    | 49%             | -7.1% to +7.3%    |
| pg           |   173.06  | 2027-01-11    | -1.0%    | 40%             | -7.4% to +4.2%    |
| platinum     |  1287.7   | 2027-01-11    | -0.9%    | 46%             | -10.9% to +11.7%  |
| pltr         |   179.83  | 2027-01-11    | -1.6%    | 45%             | -18.5% to +19.0%  |
| qcom         |   155.65  | 2027-01-11    | +0.8%    | 52%             | -13.0% to +20.7%  |
| rice         |    18.51  | 2027-01-11    | +1.5%    | 62%             | -7.6% to +6.9%    |
| rtx          |   206.04  | 2027-01-11    | +1.0%    | 56%             | -7.1% to +8.9%    |
| sap          |   196.43  | 2027-01-11    | -0.1%    | 49%             | -14.6% to +14.3%  |
| sbux         |   102.76  | 2027-01-11    | -1.8%    | 40%             | -12.8% to +6.5%   |
| servicenow   |    75.55  | 2027-01-11    | +3.6%    | 57%             | -21.1% to +39.2%  |
| shop         |   161.28  | 2027-01-11    | -4.1%    | 38%             | -20.8% to +14.5%  |
| silver       |    43.682 | 2027-01-11    | -1.7%    | 43%             | -13.8% to +14.1%  |
| solana       |    58.03  | 2027-01-10    | +0.8%    | 51%             | -24.2% to +36.0%  |
| sony         |    25.39  | 2027-01-11    | -0.1%    | 50%             | -10.2% to +10.8%  |
| soybeans     |  1264.25  | 2027-01-11    | -0.1%    | 49%             | -6.4% to +7.1%    |
| sp500        |  7066.17  | 2027-01-11    | +3.8%    | 75%             | -4.2% to +9.4%    |
| spot         |   633.95  | 2027-01-11    | -0.3%    | 49%             | -12.7% to +12.1%  |
| sugar        |    17.53  | 2027-01-11    | -0.0%    | 50%             | -10.5% to +13.7%  |
| tlt          |    81.78  | 2027-01-11    | +0.7%    | 63%             | -2.1% to +3.5%    |
| toyota       |   209.44  | 2027-01-11    | -0.2%    | 49%             | -9.1% to +10.3%   |
| tsla         |   349.17  | 2027-01-11    | +1.0%    | 53%             | -18.0% to +20.8%  |
| tsm          |   330.97  | 2027-01-11    | +0.6%    | 52%             | -16.7% to +21.2%  |
| uber         |    60.37  | 2027-01-11    | -1.2%    | 45%             | -14.5% to +12.9%  |
| unh          |   341.69  | 2027-01-11    | +3.0%    | 60%             | -12.6% to +20.8%  |
| unp          |   286.6   | 2027-01-11    | +0.2%    | 52%             | -7.6% to +8.1%    |
| ups          |   109.63  | 2027-01-11    | +2.9%    | 65%             | -8.5% to +12.5%   |
| us10y        |     4.883 | 2027-01-11    | -0.0%    | 50%             | -5.8% to +5.8%    |
| usdbrl       |     5.775 | 2027-01-11    | -0.9%    | 43%             | -6.8% to +6.8%    |
| usdcad       |     1.438 | 2027-01-11    | -0.2%    | 46%             | -2.1% to +2.2%    |
| usdchf       |     0.863 | 2027-01-11    | +0.6%    | 61%             | -2.4% to +3.4%    |
| usdcny       |     6.676 | 2027-01-11    | -0.0%    | 47%             | -0.4% to +0.5%    |
| usdinr       |    92.42  | 2027-01-11    | -0.3%    | 39%             | -2.1% to +1.5%    |
| usdjpy       |   161.56  | 2027-01-11    | +0.3%    | 59%             | -2.1% to +1.9%    |
| usdkrw       |  1323.7   | 2027-01-11    | +0.0%    | 51%             | -2.4% to +2.9%    |
| usdmxn       |    20     | 2027-01-11    | +0.0%    | 50%             | -4.3% to +4.5%    |
| usdnok       |     9.945 | 2027-01-11    | +0.2%    | 53%             | -3.5% to +3.7%    |
| usdpln       |     4.161 | 2027-01-11    | -0.2%    | 46%             | -3.7% to +3.7%    |
| usdsek       |    10.444 | 2027-01-11    | +0.3%    | 54%             | -3.3% to +3.5%    |
| usdsgd       |     1.297 | 2027-01-11    | +0.1%    | 54%             | -1.1% to +1.2%    |
| usdtry       |    51.184 | 2027-01-11    | +1.5%    | 95%             | +0.8% to +1.9%    |
| usdzar       |    17.431 | 2027-01-11    | -0.3%    | 45%             | -3.9% to +3.5%    |
| visa         |   429.4   | 2027-01-11    | +0.4%    | 53%             | -6.0% to +6.4%    |
| vix          |    23.25  | 2027-01-11    | -17.4%   | 21%             | -35.5% to +15.7%  |
| wheat        |   560.25  | 2027-01-11    | +1.4%    | 59%             | -6.1% to +12.3%   |
| wmt          |   124.17  | 2027-01-11    | +0.9%    | 56%             | -6.9% to +8.4%    |
| xom          |   152.54  | 2027-01-11    | -0.4%    | 48%             | -11.4% to +11.3%  |
| xrp          |     0.792 | 2027-01-10    | -0.2%    | 49%             | -21.6% to +37.1%  |

![aapl](plots/aapl.png)
![abnb](plots/abnb.png)
![adbe](plots/adbe.png)
![aluminum](plots/aluminum.png)
![amat](plots/amat.png)
![amd](plots/amd.png)
![amzn](plots/amzn.png)
![arm](plots/arm.png)
![asml](plots/asml.png)
![audusd](plots/audusd.png)
![avgo](plots/avgo.png)
![ba](plots/ba.png)
![bac](plots/bac.png)
![bitcoin](plots/bitcoin.png)
![brk](plots/brk.png)
![cat](plots/cat.png)
![cattle](plots/cattle.png)
![cocoa](plots/cocoa.png)
![coffee](plots/coffee.png)
![copper](plots/copper.png)
![corn](plots/corn.png)
![cost](plots/cost.png)
![cotton](plots/cotton.png)
![crm](plots/crm.png)
![cvx](plots/cvx.png)
![dax](plots/dax.png)
![dis](plots/dis.png)
![ethereum](plots/ethereum.png)
![eurusd](plots/eurusd.png)
![ftse](plots/ftse.png)
![gasoline](plots/gasoline.png)
![gbpusd](plots/gbpusd.png)
![ge](plots/ge.png)
![gold](plots/gold.png)
![googl](plots/googl.png)
![hd](plots/hd.png)
![heating_oil](plots/heating_oil.png)
![hsbc](plots/hsbc.png)
![hsi](plots/hsi.png)
![ibm](plots/ibm.png)
![intc](plots/intc.png)
![jpm](plots/jpm.png)
![ko](plots/ko.png)
![lean_hogs](plots/lean_hogs.png)
![lly](plots/lly.png)
![lmt](plots/lmt.png)
![ma](plots/ma.png)
![mcd](plots/mcd.png)
![meta](plots/meta.png)
![mrk](plots/mrk.png)
![msci_world](plots/msci_world.png)
![msft](plots/msft.png)
![mu](plots/mu.png)
![nasdaq100](plots/nasdaq100.png)
![natgas](plots/natgas.png)
![nflx](plots/nflx.png)
![nikkei](plots/nikkei.png)
![nke](plots/nke.png)
![nvda](plots/nvda.png)
![nvo](plots/nvo.png)
![oats](plots/oats.png)
![oil_brent](plots/oil_brent.png)
![oil_wti](plots/oil_wti.png)
![orange_juice](plots/orange_juice.png)
![orcl](plots/orcl.png)
![palladium](plots/palladium.png)
![pep](plots/pep.png)
![pfe](plots/pfe.png)
![pg](plots/pg.png)
![platinum](plots/platinum.png)
![pltr](plots/pltr.png)
![qcom](plots/qcom.png)
![rice](plots/rice.png)
![rtx](plots/rtx.png)
![sap](plots/sap.png)
![sbux](plots/sbux.png)
![servicenow](plots/servicenow.png)
![shop](plots/shop.png)
![silver](plots/silver.png)
![solana](plots/solana.png)
![sony](plots/sony.png)
![soybeans](plots/soybeans.png)
![sp500](plots/sp500.png)
![spot](plots/spot.png)
![sugar](plots/sugar.png)
![tlt](plots/tlt.png)
![toyota](plots/toyota.png)
![tsla](plots/tsla.png)
![tsm](plots/tsm.png)
![uber](plots/uber.png)
![unh](plots/unh.png)
![unp](plots/unp.png)
![ups](plots/ups.png)
![us10y](plots/us10y.png)
![usdbrl](plots/usdbrl.png)
![usdcad](plots/usdcad.png)
![usdchf](plots/usdchf.png)
![usdcny](plots/usdcny.png)
![usdinr](plots/usdinr.png)
![usdjpy](plots/usdjpy.png)
![usdkrw](plots/usdkrw.png)
![usdmxn](plots/usdmxn.png)
![usdnok](plots/usdnok.png)
![usdpln](plots/usdpln.png)
![usdsek](plots/usdsek.png)
![usdsgd](plots/usdsgd.png)
![usdtry](plots/usdtry.png)
![usdzar](plots/usdzar.png)
![visa](plots/visa.png)
![vix](plots/vix.png)
![wheat](plots/wheat.png)
![wmt](plots/wmt.png)
![xom](plots/xom.png)
![xrp](plots/xrp.png)

### New technologies

| series                   |     last | target date   | median   | chance higher   | range (10%-90%)   |
|:-------------------------|---------:|:--------------|:---------|:----------------|:------------------|
| adoption_ev              |   25     | 2028-01-01    | +11.9%   | 71%             | -20.4% to +38.9%  |
| adoption_internet        |   73.6   | 2028-01-01    | +5.8%    | 79%             | -2.9% to +19.5%   |
| adoption_solar           |    8.745 | 2028-01-01    | +49.5%   | 95%             | +15.3% to +94.2%  |
| adoption_wind            |    8.539 | 2028-01-01    | +6.9%    | 73%             | -9.3% to +22.4%   |
| space_launches           | 4510     | 2028-01-01    | -37.8%   | 11%             | -68.1% to +1.7%   |
| tech_composite           |    0.585 | 2027-01-09    | -5.1%    | 34%             | -18.8% to +17.3%  |
| wiki_3d_printing         |  489     | 2027-01-09    | +5.3%    | 67%             | -9.1% to +26.5%   |
| wiki_6g                  |  308     | 2027-01-09    | +24.4%   | 95%             | +3.3% to +67.8%   |
| wiki_agi                 | 1288     | 2027-01-09    | -5.7%    | 38%             | -24.0% to +35.3%  |
| wiki_ai                  | 9586     | 2027-01-09    | +3.8%    | 62%             | -11.3% to +30.3%  |
| wiki_ar                  |  263     | 2027-01-09    | +20.3%   | 89%             | -0.5% to +50.1%   |
| wiki_battery             |  192     | 2027-01-09    | +20.0%   | 78%             | -11.8% to +93.8%  |
| wiki_carbon_capture      |  115     | 2027-01-09    | +8.3%    | 63%             | -21.3% to +53.2%  |
| wiki_crispr              |  345     | 2027-01-09    | +15.1%   | 80%             | -8.7% to +48.4%   |
| wiki_cultured_meat       |  282     | 2027-01-09    | -1.1%    | 48%             | -23.9% to +48.8%  |
| wiki_data_center         | 1064     | 2027-01-09    | -11.5%   | 32%             | -33.2% to +33.1%  |
| wiki_desalination        |  168     | 2027-01-09    | +16.0%   | 72%             | -15.7% to +74.9%  |
| wiki_digital_twin        |  128     | 2027-01-09    | +26.1%   | 85%             | -6.5% to +66.1%   |
| wiki_drones              |  706     | 2027-01-09    | -0.4%    | 48%             | -15.1% to +22.9%  |
| wiki_ebike               |   84     | 2027-01-09    | -29.8%   | 19%             | -59.3% to +21.2%  |
| wiki_ev                  |  424     | 2027-01-09    | -25.5%   | 5%              | -38.1% to -4.6%   |
| wiki_exoskeleton         |  100     | 2027-01-09    | +9.5%    | 69%             | -11.5% to +37.4%  |
| wiki_fusion              |  438     | 2027-01-09    | +5.0%    | 60%             | -17.4% to +44.5%  |
| wiki_gene_therapy        |   88     | 2027-01-09    | +19.9%   | 82%             | -7.7% to +61.8%   |
| wiki_geothermal          |  113     | 2027-01-09    | +50.2%   | 95%             | +12.6% to +106.3% |
| wiki_heat_pump           |  509     | 2027-01-09    | -11.6%   | 34%             | -33.4% to +38.8%  |
| wiki_humanoid            |  278     | 2027-01-09    | -9.2%    | 32%             | -27.3% to +26.3%  |
| wiki_hydrogen            |   82     | 2027-01-09    | +32.1%   | 89%             | -1.4% to +85.0%   |
| wiki_lidar               |  565     | 2027-01-09    | +3.7%    | 61%             | -11.5% to +26.8%  |
| wiki_llm                 | 2465     | 2027-01-09    | -2.0%    | 44%             | -16.6% to +20.2%  |
| wiki_microplastics       |  139     | 2027-01-09    | +20.5%   | 82%             | -7.9% to +66.3%   |
| wiki_mrna                |  149     | 2027-01-09    | +3.9%    | 57%             | -20.1% to +54.2%  |
| wiki_neuralink           |  636     | 2027-01-09    | +19.9%   | 82%             | -6.2% to +98.3%   |
| wiki_perovskite          |   92     | 2027-01-09    | +1.5%    | 52%             | -31.0% to +59.5%  |
| wiki_quantum             | 1830     | 2027-01-09    | -20.9%   | 22%             | -39.4% to +24.2%  |
| wiki_self_driving        |  256     | 2027-01-09    | +16.5%   | 81%             | -7.2% to +52.1%   |
| wiki_semaglutide         | 1013     | 2027-01-09    | +2.4%    | 55%             | -16.2% to +35.5%  |
| wiki_smr                 |  327     | 2027-01-09    | -7.8%    | 34%             | -27.2% to +29.0%  |
| wiki_sodium_battery      |  262     | 2027-01-09    | -7.7%    | 37%             | -30.2% to +50.2%  |
| wiki_solid_state_battery |  192     | 2027-01-09    | +20.0%   | 78%             | -11.8% to +93.8%  |
| wiki_space_tourism       |  106     | 2027-01-09    | -6.4%    | 35%             | -26.6% to +25.2%  |
| wiki_starlink            | 1300     | 2027-01-09    | +29.4%   | 84%             | -7.7% to +124.3%  |
| wiki_starship            | 1189     | 2027-01-09    | +20.4%   | 74%             | -13.1% to +152.1% |
| wiki_synthetic_diamond   |  272     | 2027-01-09    | -0.4%    | 49%             | -20.0% to +31.4%  |
| wiki_vertical_farming    |   74     | 2027-01-09    | +29.7%   | 89%             | -1.2% to +76.7%   |
| wiki_vr                  |  442     | 2027-01-09    | -8.1%    | 28%             | -23.7% to +14.4%  |

![adoption_ev](plots/adoption_ev.png)
![adoption_internet](plots/adoption_internet.png)
![adoption_solar](plots/adoption_solar.png)
![adoption_wind](plots/adoption_wind.png)
![space_launches](plots/space_launches.png)
![tech_composite](plots/tech_composite.png)
![wiki_3d_printing](plots/wiki_3d_printing.png)
![wiki_6g](plots/wiki_6g.png)
![wiki_agi](plots/wiki_agi.png)
![wiki_ai](plots/wiki_ai.png)
![wiki_ar](plots/wiki_ar.png)
![wiki_battery](plots/wiki_battery.png)
![wiki_carbon_capture](plots/wiki_carbon_capture.png)
![wiki_crispr](plots/wiki_crispr.png)
![wiki_cultured_meat](plots/wiki_cultured_meat.png)
![wiki_data_center](plots/wiki_data_center.png)
![wiki_desalination](plots/wiki_desalination.png)
![wiki_digital_twin](plots/wiki_digital_twin.png)
![wiki_drones](plots/wiki_drones.png)
![wiki_ebike](plots/wiki_ebike.png)
![wiki_ev](plots/wiki_ev.png)
![wiki_exoskeleton](plots/wiki_exoskeleton.png)
![wiki_fusion](plots/wiki_fusion.png)
![wiki_gene_therapy](plots/wiki_gene_therapy.png)
![wiki_geothermal](plots/wiki_geothermal.png)
![wiki_heat_pump](plots/wiki_heat_pump.png)
![wiki_humanoid](plots/wiki_humanoid.png)
![wiki_hydrogen](plots/wiki_hydrogen.png)
![wiki_lidar](plots/wiki_lidar.png)
![wiki_llm](plots/wiki_llm.png)
![wiki_microplastics](plots/wiki_microplastics.png)
![wiki_mrna](plots/wiki_mrna.png)
![wiki_neuralink](plots/wiki_neuralink.png)
![wiki_perovskite](plots/wiki_perovskite.png)
![wiki_quantum](plots/wiki_quantum.png)
![wiki_self_driving](plots/wiki_self_driving.png)
![wiki_semaglutide](plots/wiki_semaglutide.png)
![wiki_smr](plots/wiki_smr.png)
![wiki_sodium_battery](plots/wiki_sodium_battery.png)
![wiki_solid_state_battery](plots/wiki_solid_state_battery.png)
![wiki_space_tourism](plots/wiki_space_tourism.png)
![wiki_starlink](plots/wiki_starlink.png)
![wiki_starship](plots/wiki_starship.png)
![wiki_synthetic_diamond](plots/wiki_synthetic_diamond.png)
![wiki_vertical_farming](plots/wiki_vertical_farming.png)
![wiki_vr](plots/wiki_vr.png)

### Weather and the planet

| series               |   last | target date   | median   | chance higher   | range (10%-90%)    |
|:---------------------|-------:|:--------------|:---------|:----------------|:-------------------|
| quakes_m45           | 19     | 2026-12-26    | -15.6%   | 33%             | -45.8% to +41.2%   |
| rain_berlin          |  1.1   | 2026-12-26    | -86.1%   | 32%             | -134.4% to +264.4% |
| rain_cape_town       |  2.9   | 2026-12-25    | -99.4%   | 5%              | -100.0% to -44.6%  |
| rain_dubai           |  0     | 2026-12-26    | +inf%    | 54%             | -inf% to +inf%     |
| rain_lagos           |  0     | 2026-12-26    | +inf%    | 95%             | +inf% to +inf%     |
| rain_london          |  0     | 2026-12-26    | +inf%    | 57%             | -inf% to +inf%     |
| rain_los_angeles     |  0     | 2026-12-26    | -inf%    | 50%             | -inf% to +inf%     |
| rain_madrid          |  0     | 2026-12-26    | +inf%    | 51%             | -inf% to +inf%     |
| rain_mexico_city     |  0.5   | 2026-12-26    | -54.9%   | 30%             | -78.2% to +215.0%  |
| rain_mumbai          |  0     | 2026-12-26    | -inf%    | 49%             | -inf% to +inf%     |
| rain_new_delhi       |  1.9   | 2026-12-26    | -95.4%   | 5%              | -97.9% to -13.3%   |
| rain_new_york        |  0     | 2026-12-26    | +inf%    | 54%             | -inf% to +inf%     |
| rain_paris           |  0.6   | 2026-12-26    | -62.8%   | 42%             | -141.3% to +747.2% |
| rain_sao_paulo       | 10.1   | 2026-12-26    | -35.2%   | 36%             | -109.6% to +122.3% |
| rain_seoul           |  0     | 2026-12-26    | +inf%    | 95%             | +inf% to +inf%     |
| rain_singapore       |  4.3   | 2026-12-25    | +22.7%   | 55%             | -126.6% to +386.4% |
| rain_sydney          |  0     | 2026-12-26    | +inf%    | 57%             | -inf% to +inf%     |
| rain_tokyo           |  0.1   | 2026-12-26    | +20.7%   | 53%             | -43.5% to +6135.4% |
| rain_toronto         |  0     | 2026-12-26    | +inf%    | 53%             | -inf% to +inf%     |
| weather_arctic_ice   | 10.667 | 2026-12-25    | +10.7%   | 95%             | +8.3% to +14.3%    |
| weather_bangkok      | 34.8   | 2026-12-26    | -3.2%    | 27%             | -10.2% to +3.4%    |
| weather_berlin       |  2.5   | 2026-12-26    | +9.5%    | 53%             | -168.7% to +230.6% |
| weather_buenos_aires | 29.4   | 2026-12-26    | -1.5%    | 45%             | -16.9% to +13.3%   |
| weather_cairo        | 20.3   | 2026-12-26    | +1.2%    | 55%             | -11.3% to +16.6%   |
| weather_cape_town    | 22.3   | 2026-12-26    | +15.0%   | 85%             | -2.8% to +43.2%    |
| weather_dubai        | 23.1   | 2026-12-25    | +8.3%    | 82%             | -3.1% to +22.5%    |
| weather_istanbul     | 11.9   | 2026-12-26    | -15.6%   | 34%             | -59.3% to +32.3%   |
| weather_jakarta      | 31.6   | 2026-12-26    | +1.2%    | 58%             | -6.3% to +7.6%     |
| weather_lagos        | 33     | 2026-12-26    | -2.1%    | 24%             | -6.5% to +1.6%     |
| weather_london       | 10.8   | 2026-12-26    | -23.9%   | 19%             | -54.4% to +11.7%   |
| weather_los_angeles  | 19.3   | 2026-12-26    | +4.2%    | 59%             | -17.5% to +32.5%   |
| weather_madrid       | 12.5   | 2026-12-26    | -21.0%   | 17%             | -48.3% to +7.0%    |
| weather_mexico_city  | 22.7   | 2026-12-26    | -1.0%    | 46%             | -15.6% to +10.1%   |
| weather_mumbai       | 31.5   | 2026-12-26    | +3.1%    | 70%             | -4.4% to +10.7%    |
| weather_nairobi      | 22.7   | 2026-12-26    | +15.5%   | 95%             | +4.0% to +26.0%    |
| weather_new_delhi    | 21.5   | 2026-12-26    | -6.6%    | 26%             | -23.2% to +6.4%    |
| weather_new_york     |  8.6   | 2026-12-26    | -36.2%   | 27%             | -112.6% to +41.3%  |
| weather_paris        |  9.1   | 2026-12-26    | -23.4%   | 28%             | -70.5% to +31.1%   |
| weather_sao_paulo    | 28     | 2026-12-26    | -0.7%    | 48%             | -18.1% to +14.1%   |
| weather_seoul        |  5.6   | 2026-12-25    | -43.2%   | 27%             | -136.2% to +46.8%  |
| weather_singapore    | 33.1   | 2026-12-26    | -2.0%    | 27%             | -8.1% to +1.8%     |
| weather_sydney       | 31.3   | 2026-12-26    | -12.6%   | 22%             | -29.0% to +9.0%    |
| weather_tokyo        | 14.2   | 2026-12-26    | -22.2%   | 19%             | -53.3% to +10.6%   |
| weather_toronto      |  6.3   | 2026-12-26    | -66.9%   | 18%             | -159.3% to +25.6%  |
| weather_world_air    | 13.715 | 2026-12-21    | -1.9%    | 12%             | -4.5% to +0.1%     |
| weather_world_sea    | 21     | 2026-12-05    | +0.0%    | 54%             | -0.2% to +0.2%     |

![quakes_m45](plots/quakes_m45.png)
![rain_berlin](plots/rain_berlin.png)
![rain_cape_town](plots/rain_cape_town.png)
![rain_dubai](plots/rain_dubai.png)
![rain_lagos](plots/rain_lagos.png)
![rain_london](plots/rain_london.png)
![rain_los_angeles](plots/rain_los_angeles.png)
![rain_madrid](plots/rain_madrid.png)
![rain_mexico_city](plots/rain_mexico_city.png)
![rain_mumbai](plots/rain_mumbai.png)
![rain_new_delhi](plots/rain_new_delhi.png)
![rain_new_york](plots/rain_new_york.png)
![rain_paris](plots/rain_paris.png)
![rain_sao_paulo](plots/rain_sao_paulo.png)
![rain_seoul](plots/rain_seoul.png)
![rain_singapore](plots/rain_singapore.png)
![rain_sydney](plots/rain_sydney.png)
![rain_tokyo](plots/rain_tokyo.png)
![rain_toronto](plots/rain_toronto.png)
![weather_arctic_ice](plots/weather_arctic_ice.png)
![weather_bangkok](plots/weather_bangkok.png)
![weather_berlin](plots/weather_berlin.png)
![weather_buenos_aires](plots/weather_buenos_aires.png)
![weather_cairo](plots/weather_cairo.png)
![weather_cape_town](plots/weather_cape_town.png)
![weather_dubai](plots/weather_dubai.png)
![weather_istanbul](plots/weather_istanbul.png)
![weather_jakarta](plots/weather_jakarta.png)
![weather_lagos](plots/weather_lagos.png)
![weather_london](plots/weather_london.png)
![weather_los_angeles](plots/weather_los_angeles.png)
![weather_madrid](plots/weather_madrid.png)
![weather_mexico_city](plots/weather_mexico_city.png)
![weather_mumbai](plots/weather_mumbai.png)
![weather_nairobi](plots/weather_nairobi.png)
![weather_new_delhi](plots/weather_new_delhi.png)
![weather_new_york](plots/weather_new_york.png)
![weather_paris](plots/weather_paris.png)
![weather_sao_paulo](plots/weather_sao_paulo.png)
![weather_seoul](plots/weather_seoul.png)
![weather_singapore](plots/weather_singapore.png)
![weather_sydney](plots/weather_sydney.png)
![weather_tokyo](plots/weather_tokyo.png)
![weather_toronto](plots/weather_toronto.png)
![weather_world_air](plots/weather_world_air.png)
![weather_world_sea](plots/weather_world_sea.png)

## 9. The long-term monitor

Every sealed forecast that has come due, scored against what really happened. Unlike the backtest, none of these could have been fitted to the outcome. Run `psychohistory monitor` for the same in the terminal; the app's Monitor view draws it month by month.

| Model | Forecasts | Weekly batches | Skill vs "no change" | In 80% range | Right direction | Brier |
|---|---|---|---|---|---|---|
| auto-ets | 22435 | 22 | -0.0% | 82% | 55% | 0.240 |
| chronos-bolt | 22435 | 22 | +14.7% | 72% | 68% | 0.198 |
| ensemble | 22435 | 22 | +9.1% | 81% | 66% | 0.199 |
| radiant | 18857 | 16 | +8.8% | 73% | 69% | 0.190 |
| radiant-core | 18857 | 16 | +0.3% | 71% | 64% | 0.241 |
| seldon | 18857 | 16 | +4.7% | 72% | 68% | 0.196 |
| seldon-laws | 21271 | 20 | +2.6% | 69% | 60% | 0.215 |
| timesfm-2.5 | 22435 | 22 | +10.9% | 71% | 68% | 0.195 |

**Is timesfm-2.5 really better than "no change"?** A Diebold-Mariano test on the weekly batches (Newey-West variance, as the batches' horizons overlap, with the Harvey-Leybourne-Newbold small-sample correction and Student's t):

- All areas: better than no change (p = 0.00)
- Stock and value markets: not distinguishable from no change (p = 0.27)
- World events in the news: better than no change (p = 0.00)
- Political events: better than no change (p = 0.01)
- New technologies: better than no change (p = 0.00)
- Weather and the planet: better than no change (p = 0.00)

**Drift alarms** (forecasts due in the last 13 weeks): 635 raised. Every forecaster is tested on every series at once, so alarms must pass a Benjamini-Hochberg false-discovery cut of 5%.
- auto-ets on coffee: edge lost
- auto-ets on gbpusd: range too wide
- auto-ets on hsi: range too wide
- auto-ets on news_earthquake: range too wide
- auto-ets on news_energy: edge lost
- auto-ets on news_heatwave: range too wide
- auto-ets on news_inflation: edge lost
- auto-ets on nke: range too wide
- auto-ets on platinum: edge lost
- auto-ets on politics_un: range too wide
- auto-ets on rain_cape_town: range too wide
- auto-ets on rain_dubai: range too wide
- auto-ets on rain_dubai: edge lost
- auto-ets on rain_mexico_city: edge lost
- auto-ets on rain_mumbai: range too wide
- auto-ets on rain_new_delhi: range too wide
- auto-ets on rain_singapore: range too wide
- auto-ets on rain_sydney: edge lost
- auto-ets on rain_tokyo: range too wide
- auto-ets on rain_tokyo: edge lost
- auto-ets on silver: edge lost
- auto-ets on soybeans: range too wide
- auto-ets on usdjpy: range too wide
- auto-ets on usdkrw: range too wide
- auto-ets on usdmxn: range too wide
- auto-ets on weather_lagos: edge lost
- auto-ets on weather_mumbai: range too wide
- auto-ets on weather_new_delhi: range too wide
- auto-ets on weather_sao_paulo: edge lost
- auto-ets on weather_seoul: range too wide
- auto-ets on weather_world_sea: edge lost
- auto-ets on wiki_6g: range too wide
- auto-ets on wiki_agi: range too wide
- auto-ets on wiki_ar: range too wide
- auto-ets on wiki_carbon_capture: edge lost
- auto-ets on wiki_desalination: range too wide
- auto-ets on wiki_exoskeleton: range too wide
- auto-ets on wiki_heat_pump: range too wide
- auto-ets on wiki_microplastics: range too wide
- auto-ets on wiki_neuralink: range too wide
- auto-ets on wiki_synthetic_diamond: range too wide
- auto-ets on wmt: edge lost
- chronos-bolt on aapl: edge lost
- chronos-bolt on adbe: range too wide
- chronos-bolt on hsi: range too wide
- chronos-bolt on intc: range too wide
- chronos-bolt on news_energy: edge lost
- chronos-bolt on news_heatwave: edge lost
- chronos-bolt on nflx: edge lost
- chronos-bolt on nke: range too wide
- chronos-bolt on politics_debt: edge lost
- chronos-bolt on rain_dubai: edge lost
- chronos-bolt on rain_mumbai: range too wide
- chronos-bolt on rain_new_delhi: edge lost
- chronos-bolt on rain_singapore: range too wide
- chronos-bolt on soybeans: range too wide
- chronos-bolt on sugar: range too wide
- chronos-bolt on usdbrl: range too wide
- chronos-bolt on usdjpy: range too wide
- chronos-bolt on usdkrw: range too wide
- chronos-bolt on usdmxn: range too wide
- chronos-bolt on visa: range too wide
- chronos-bolt on vix: edge lost
- chronos-bolt on weather_mumbai: range too wide
- chronos-bolt on weather_seoul: range too wide
- chronos-bolt on weather_toronto: edge lost
- chronos-bolt on weather_world_sea: edge lost
- chronos-bolt on wiki_6g: edge lost
- ensemble on coffee: edge lost
- ensemble on hsi: range too wide
- ensemble on intc: range too wide
- ensemble on news_earthquake: range too wide
- ensemble on news_energy: edge lost
- ensemble on news_heatwave: range too wide
- ensemble on news_heatwave: edge lost
- ensemble on nflx: range too wide
- ensemble on nke: range too wide
- ensemble on politics_ceasefire: edge lost
- ensemble on rain_cape_town: range too wide
- ensemble on rain_dubai: range too wide
- ensemble on rain_dubai: edge lost
- ensemble on rain_mexico_city: edge lost
- ensemble on rain_mumbai: range too wide
- ensemble on rain_new_delhi: range too wide
- ensemble on rain_new_delhi: edge lost
- ensemble on rain_singapore: range too wide
- ensemble on soybeans: range too wide
- ensemble on sugar: range too wide
- ensemble on usdcad: edge lost
- ensemble on usdjpy: range too wide
- ensemble on usdkrw: range too wide
- ensemble on usdmxn: range too wide
- ensemble on visa: range too wide
- ensemble on weather_mumbai: range too wide
- ensemble on weather_seoul: range too wide
- ensemble on weather_world_sea: edge lost
- ensemble on wiki_6g: edge lost
- ensemble on wiki_agi: range too wide
- ensemble on wiki_desalination: range too wide
- ensemble on wiki_neuralink: range too wide
- ensemble on wiki_synthetic_diamond: range too wide
- ensemble on wmt: edge lost
- radiant on amzn: range too wide
- radiant on cattle: edge lost
- radiant on gbpusd: range too wide
- radiant on hsi: range too wide
- radiant on intc: range too wide
- radiant on jpm: edge lost
- radiant on mcd: edge lost
- radiant on meta: range too wide
- radiant on news_energy: edge lost
- radiant on news_heatwave: edge lost
- radiant on nflx: range too wide
- radiant on nke: range too wide
- radiant on politics_debt: edge lost
- radiant on rain_dubai: edge lost
- radiant on rain_mumbai: range too wide
- radiant on rain_new_delhi: edge lost
- radiant on soybeans: range too wide
- radiant on sugar: range too wide
- radiant on usdbrl: range too wide
- radiant on usdkrw: range too wide
- radiant on usdmxn: range too wide
- radiant on weather_toronto: edge lost
- radiant on weather_world_sea: edge lost
- radiant on wiki_6g: edge lost
- radiant on wiki_synthetic_diamond: range too wide
- radiant-core on dax: range too wide
- radiant-core on dis: range too wide
- radiant-core on gbpusd: range too wide
- radiant-core on hsi: range too wide
- radiant-core on news_heatwave: range too wide
- radiant-core on news_housing: edge lost
- radiant-core on news_war: edge lost
- radiant-core on nflx: range too wide
- radiant-core on nke: range too wide
- radiant-core on rain_cape_town: range too wide
- radiant-core on rain_dubai: range too wide
- radiant-core on rain_mumbai: range too wide
- radiant-core on rain_new_delhi: range too wide
- radiant-core on rain_singapore: range too wide
- radiant-core on rain_sydney: range too wide
- radiant-core on rain_tokyo: range too wide
- radiant-core on soybeans: range too wide
- radiant-core on usdjpy: range too wide
- radiant-core on usdkrw: range too wide
- radiant-core on usdmxn: range too wide
- radiant-core on weather_lagos: edge lost
- radiant-core on weather_mumbai: range too wide
- radiant-core on weather_seoul: range too wide
- radiant-core on weather_world_sea: edge lost
- radiant-core on wiki_cultured_meat: edge lost
- seldon on gbpusd: range too wide
- seldon on hsi: range too wide
- seldon on news_energy: edge lost
- seldon on news_heatwave: edge lost
- seldon on nflx: range too wide
- seldon on nke: range too wide
- seldon on politics_debt: edge lost
- seldon on rain_dubai: edge lost
- seldon on rain_mumbai: range too wide
- seldon on rain_new_delhi: edge lost
- seldon on rain_singapore: range too wide
- seldon on soybeans: range too wide
- seldon on usdjpy: range too wide
- seldon on usdkrw: range too wide
- seldon on usdmxn: range too wide
- seldon on weather_mumbai: range too wide
- seldon on weather_seoul: range too wide
- seldon on weather_toronto: edge lost
- seldon on weather_world_sea: edge lost
- seldon on wiki_6g: edge lost
- seldon-laws on adbe: edge lost
- seldon-laws on amd: edge lost
- seldon-laws on brk: edge lost
- seldon-laws on cotton: edge lost
- seldon-laws on dax: range too wide
- seldon-laws on ftse: edge lost
- seldon-laws on gbpusd: edge lost
- seldon-laws on hsi: range too wide
- seldon-laws on intc: range too wide
- seldon-laws on intc: edge lost
- seldon-laws on meta: range too wide
- seldon-laws on news_heatwave: range too wide
- seldon-laws on news_shortage: edge lost
- seldon-laws on nke: range too wide
- seldon-laws on rain_dubai: edge lost
- seldon-laws on rain_mumbai: range too wide
- seldon-laws on rain_new_delhi: range too wide
- seldon-laws on rain_new_delhi: edge lost
- seldon-laws on rain_sydney: edge lost
- seldon-laws on rain_tokyo: range too wide
- seldon-laws on rain_tokyo: edge lost
- seldon-laws on soybeans: range too wide
- seldon-laws on sugar: edge lost
- seldon-laws on usdinr: edge lost
- seldon-laws on usdjpy: edge lost
- seldon-laws on usdkrw: range too wide
- seldon-laws on usdmxn: range too wide
- seldon-laws on weather_berlin: edge lost
- seldon-laws on weather_new_delhi: edge lost
- seldon-laws on weather_seoul: range too wide
- seldon-laws on wiki_6g: edge lost
- seldon-laws on wiki_agi: edge lost
- seldon-laws on wiki_heat_pump: edge lost
- timesfm-2.5 on amzn: range too wide
- timesfm-2.5 on ba: range too wide
- timesfm-2.5 on coffee: edge lost
- timesfm-2.5 on hsi: range too wide
- timesfm-2.5 on intc: range too wide
- timesfm-2.5 on jpm: edge lost
- timesfm-2.5 on mcd: edge lost
- timesfm-2.5 on news_energy: edge lost
- timesfm-2.5 on news_heatwave: edge lost
- timesfm-2.5 on nikkei: range too wide
- timesfm-2.5 on nke: range too wide
- timesfm-2.5 on politics_debt: edge lost
- timesfm-2.5 on rain_dubai: edge lost
- timesfm-2.5 on rain_mumbai: range too wide
- timesfm-2.5 on rain_new_delhi: edge lost
- timesfm-2.5 on soybeans: range too wide
- timesfm-2.5 on sugar: range too wide
- timesfm-2.5 on usdbrl: range too wide
- timesfm-2.5 on usdcad: edge lost
- timesfm-2.5 on usdinr: edge lost
- timesfm-2.5 on usdmxn: range too wide
- timesfm-2.5 on weather_toronto: edge lost
- timesfm-2.5 on weather_world_sea: edge lost
- timesfm-2.5 on wiki_6g: edge lost
- timesfm-2.5 on wiki_synthetic_diamond: range too wide
- timesfm-2.5 on wmt: edge lost
- auto-ets on aapl: range too wide
- auto-ets on amzn: range too wide
- auto-ets on audusd: range too wide
- auto-ets on bitcoin: range too narrow
- auto-ets on cocoa: range too wide
- auto-ets on gold: range too narrow
- auto-ets on jpm: worse than no change
- auto-ets on msci_world: range too narrow
- auto-ets on msci_world: worse than no change
- auto-ets on msft: range too narrow
- auto-ets on nasdaq100: worse than no change
- auto-ets on news_cyber: range too narrow
- auto-ets on news_floods: range too narrow
- auto-ets on news_housing: range too narrow
- auto-ets on news_shortage: range too narrow
- auto-ets on nflx: range too wide
- auto-ets on nikkei: worse than no change
- auto-ets on nvda: range too narrow
- auto-ets on platinum: range too wide
- auto-ets on politics_ceasefire: range too wide
- auto-ets on politics_debt: range too narrow
- auto-ets on politics_nato: range too wide
- auto-ets on politics_sanctions: range too wide
- auto-ets on politics_strikes: range too wide
- auto-ets on quakes_m45: range too wide
- auto-ets on rain_london: range too wide
- auto-ets on rain_new_york: range too wide
- auto-ets on rain_paris: range too wide
- auto-ets on rain_sydney: range too wide
- auto-ets on silver: range too narrow
- auto-ets on sp500: range too narrow
- auto-ets on sp500: worse than no change
- auto-ets on tech_composite: range too wide
- auto-ets on tlt: range too wide
- auto-ets on visa: range too wide
- auto-ets on weather_cape_town: range too wide
- auto-ets on weather_london: range too wide
- auto-ets on weather_toronto: range too wide
- auto-ets on wiki_ai: range too wide
- auto-ets on wiki_ar: worse than no change
- auto-ets on wiki_battery: range too wide
- auto-ets on wiki_crispr: range too wide
- auto-ets on wiki_crispr: worse than no change
- auto-ets on wiki_cultured_meat: range too wide
- auto-ets on wiki_drones: range too wide
- auto-ets on wiki_fusion: range too wide
- auto-ets on wiki_gene_therapy: range too wide
- auto-ets on wiki_humanoid: range too wide
- auto-ets on wiki_llm: range too wide
- auto-ets on wiki_mrna: range too wide
- auto-ets on wiki_semaglutide: range too wide
- auto-ets on wiki_smr: range too wide
- auto-ets on wiki_solid_state_battery: range too wide
- auto-ets on wiki_space_tourism: range too wide
- auto-ets on wiki_starship: range too wide
- auto-ets on wiki_vertical_farming: range too narrow
- chronos-bolt on amd: range too wide
- chronos-bolt on amzn: range too wide
- chronos-bolt on audusd: range too wide
- chronos-bolt on audusd: worse than no change
- chronos-bolt on bitcoin: range too narrow
- chronos-bolt on copper: worse than no change
- chronos-bolt on dis: range too wide
- chronos-bolt on msft: range too narrow
- chronos-bolt on news_climate: range too narrow
- chronos-bolt on news_composite: range too narrow
- chronos-bolt on news_cyber: range too narrow
- chronos-bolt on news_drought: range too narrow
- chronos-bolt on news_earthquake: range too narrow
- chronos-bolt on news_election: range too narrow
- chronos-bolt on news_floods: range too narrow
- chronos-bolt on news_housing: range too narrow
- chronos-bolt on news_inflation: range too narrow
- chronos-bolt on news_jobs: range too narrow
- chronos-bolt on news_pandemic: range too narrow
- chronos-bolt on news_protest: range too narrow
- chronos-bolt on news_shortage: range too narrow
- chronos-bolt on news_war: range too narrow
- chronos-bolt on news_wildfire: range too narrow
- chronos-bolt on nflx: range too wide
- chronos-bolt on nvda: range too narrow
- chronos-bolt on politics_impeachment: range too narrow
- chronos-bolt on politics_referendum: range too narrow
- chronos-bolt on politics_strikes: range too narrow
- chronos-bolt on rain_dubai: range too wide
- chronos-bolt on rain_lagos: range too narrow
- chronos-bolt on rain_new_delhi: worse than no change
- chronos-bolt on rain_paris: range too wide
- chronos-bolt on rain_sao_paulo: range too wide
- chronos-bolt on tech_composite: range too narrow
- chronos-bolt on weather_lagos: range too narrow
- chronos-bolt on weather_los_angeles: range too wide
- chronos-bolt on weather_new_delhi: range too wide
- chronos-bolt on weather_singapore: range too narrow
- chronos-bolt on weather_world_sea: range too wide
- chronos-bolt on weather_world_sea: worse than no change
- chronos-bolt on wiki_ai: range too wide
- chronos-bolt on wiki_battery: range too wide
- chronos-bolt on wiki_ev: range too narrow
- chronos-bolt on wiki_fusion: range too wide
- chronos-bolt on wiki_llm: range too narrow
- chronos-bolt on wiki_quantum: range too narrow
- chronos-bolt on wiki_semaglutide: range too wide
- chronos-bolt on wiki_space_tourism: range too wide
- chronos-bolt on wiki_starship: range too wide
- chronos-bolt on wiki_synthetic_diamond: range too wide
- chronos-bolt on wiki_vr: range too narrow
- ensemble on aapl: range too wide
- ensemble on amzn: range too wide
- ensemble on audusd: range too wide
- ensemble on bitcoin: range too narrow
- ensemble on cocoa: range too wide
- ensemble on dis: range too wide
- ensemble on gbpusd: range too wide
- ensemble on msci_world: range too narrow
- ensemble on msft: range too narrow
- ensemble on news_ai: range too narrow
- ensemble on news_climate: range too narrow
- ensemble on news_composite: range too narrow
- ensemble on news_cyber: range too narrow
- ensemble on news_housing: range too narrow
- ensemble on news_jobs: range too narrow
- ensemble on news_pandemic: range too narrow
- ensemble on news_shortage: range too narrow
- ensemble on news_space: range too wide
- ensemble on news_wildfire: range too narrow
- ensemble on nflx: worse than no change
- ensemble on nvda: range too narrow
- ensemble on politics_ceasefire: range too wide
- ensemble on politics_nato: range too wide
- ensemble on politics_sanctions: range too wide
- ensemble on politics_un: range too wide
- ensemble on quakes_m45: range too wide
- ensemble on rain_new_york: range too wide
- ensemble on rain_paris: range too wide
- ensemble on rain_sydney: range too wide
- ensemble on sp500: range too narrow
- ensemble on tech_composite: range too wide
- ensemble on weather_lagos: range too narrow
- ensemble on weather_london: range too wide
- ensemble on weather_new_delhi: range too wide
- ensemble on weather_new_york: range too wide
- ensemble on weather_sao_paulo: range too wide
- ensemble on weather_world_sea: range too wide
- ensemble on wiki_6g: range too wide
- ensemble on wiki_ai: range too wide
- ensemble on wiki_ar: range too wide
- ensemble on wiki_battery: range too wide
- ensemble on wiki_carbon_capture: range too wide
- ensemble on wiki_crispr: range too wide
- ensemble on wiki_cultured_meat: range too wide
- ensemble on wiki_fusion: range too wide
- ensemble on wiki_gene_therapy: range too wide
- ensemble on wiki_heat_pump: range too wide
- ensemble on wiki_humanoid: range too wide
- ensemble on wiki_semaglutide: range too wide
- ensemble on wiki_smr: range too wide
- ensemble on wiki_solid_state_battery: range too wide
- ensemble on wiki_space_tourism: range too wide
- ensemble on wiki_starship: range too wide
- ensemble on wiki_vr: range too narrow
- radiant on audusd: range too wide
- radiant on ba: range too wide
- radiant on bitcoin: range too narrow
- radiant on brk: worse than no change
- radiant on cocoa: range too wide
- radiant on dax: range too wide
- radiant on dis: range too wide
- radiant on jpm: worse than no change
- radiant on msci_world: range too narrow
- radiant on natgas: range too wide
- radiant on news_climate: range too narrow
- radiant on news_composite: range too narrow
- radiant on news_cyber: range too narrow
- radiant on news_drought: range too narrow
- radiant on news_earthquake: range too narrow
- radiant on news_election: range too narrow
- radiant on news_floods: range too narrow
- radiant on news_heatwave: range too narrow
- radiant on news_housing: range too narrow
- radiant on news_inflation: range too narrow
- radiant on news_jobs: range too narrow
- radiant on news_pandemic: range too narrow
- radiant on news_protest: range too narrow
- radiant on news_shortage: range too narrow
- radiant on news_space: range too wide
- radiant on news_war: range too narrow
- radiant on news_wildfire: range too narrow
- radiant on nikkei: range too wide
- radiant on nvda: range too narrow
- radiant on politics_impeachment: range too narrow
- radiant on politics_referendum: range too narrow
- radiant on politics_strikes: range too narrow
- radiant on rain_dubai: range too wide
- radiant on rain_paris: range too wide
- radiant on rain_seoul: range too narrow
- radiant on rain_singapore: range too wide
- radiant on rain_sydney: range too wide
- radiant on sp500: range too narrow
- radiant on usdjpy: range too wide
- radiant on visa: range too wide
- radiant on weather_lagos: range too narrow
- radiant on weather_los_angeles: range too wide
- radiant on weather_singapore: range too narrow
- radiant on wiki_ai: range too wide
- radiant on wiki_drones: range too narrow
- radiant on wiki_ev: range too narrow
- radiant on wiki_humanoid: range too wide
- radiant on wiki_quantum: range too narrow
- radiant on wiki_vr: range too narrow
- radiant-core on aapl: range too wide
- radiant-core on amzn: range too wide
- radiant-core on bitcoin: range too narrow
- radiant-core on cocoa: range too wide
- radiant-core on copper: worse than no change
- radiant-core on crm: range too narrow
- radiant-core on gold: range too narrow
- radiant-core on msft: range too narrow
- radiant-core on natgas: range too wide
- radiant-core on news_composite: range too narrow
- radiant-core on news_election: range too narrow
- radiant-core on news_floods: range too narrow
- radiant-core on news_housing: range too narrow
- radiant-core on news_inflation: range too narrow
- radiant-core on news_jobs: range too narrow
- radiant-core on news_pandemic: range too narrow
- radiant-core on news_shortage: range too narrow
- radiant-core on news_war: range too narrow
- radiant-core on nvda: range too narrow
- radiant-core on platinum: range too wide
- radiant-core on politics_debt: range too narrow
- radiant-core on politics_hostage: range too narrow
- radiant-core on politics_referendum: range too narrow
- radiant-core on politics_strikes: range too wide
- radiant-core on rain_lagos: range too wide
- radiant-core on rain_london: range too wide
- radiant-core on rain_mexico_city: range too wide
- radiant-core on rain_new_york: range too wide
- radiant-core on rain_paris: range too wide
- radiant-core on rain_sao_paulo: range too wide
- radiant-core on sp500: range too narrow
- radiant-core on tech_composite: range too narrow
- radiant-core on tlt: range too wide
- radiant-core on usdjpy: worse than no change
- radiant-core on visa: range too wide
- radiant-core on vix: range too narrow
- radiant-core on weather_new_delhi: range too wide
- radiant-core on weather_sydney: range too narrow
- radiant-core on weather_world_sea: range too wide
- radiant-core on wiki_6g: range too wide
- radiant-core on wiki_ai: range too narrow
- radiant-core on wiki_carbon_capture: range too narrow
- radiant-core on wiki_ev: range too narrow
- radiant-core on wiki_llm: range too narrow
- radiant-core on wiki_neuralink: range too wide
- radiant-core on wiki_quantum: range too narrow
- radiant-core on wiki_self_driving: range too narrow
- radiant-core on wiki_smr: range too narrow
- radiant-core on wiki_vr: range too narrow
- seldon on amzn: range too wide
- seldon on audusd: range too wide
- seldon on bitcoin: range too narrow
- seldon on cocoa: range too wide
- seldon on copper: worse than no change
- seldon on dis: range too wide
- seldon on ftse: range too narrow
- seldon on gold: range too narrow
- seldon on msci_world: range too narrow
- seldon on msft: range too narrow
- seldon on news_climate: range too narrow
- seldon on news_composite: range too narrow
- seldon on news_cyber: range too narrow
- seldon on news_drought: range too narrow
- seldon on news_earthquake: range too narrow
- seldon on news_election: range too narrow
- seldon on news_floods: range too narrow
- seldon on news_housing: range too narrow
- seldon on news_inflation: range too narrow
- seldon on news_jobs: range too narrow
- seldon on news_pandemic: range too narrow
- seldon on news_protest: range too narrow
- seldon on news_shortage: range too narrow
- seldon on news_war: range too narrow
- seldon on news_wildfire: range too narrow
- seldon on nvda: range too narrow
- seldon on platinum: range too wide
- seldon on politics_impeachment: range too narrow
- seldon on politics_referendum: range too narrow
- seldon on politics_strikes: range too narrow
- seldon on rain_dubai: range too wide
- seldon on rain_lagos: range too narrow
- seldon on rain_new_delhi: worse than no change
- seldon on rain_paris: range too wide
- seldon on rain_sao_paulo: range too wide
- seldon on sp500: range too narrow
- seldon on vix: range too narrow
- seldon on weather_lagos: range too narrow
- seldon on weather_los_angeles: range too wide
- seldon on weather_new_delhi: range too wide
- seldon on weather_singapore: range too narrow
- seldon on wiki_ai: range too wide
- seldon on wiki_ev: range too narrow
- seldon on wiki_fusion: range too wide
- seldon on wiki_humanoid: range too wide
- seldon on wiki_quantum: range too narrow
- seldon on wiki_semaglutide: range too wide
- seldon on wiki_space_tourism: range too wide
- seldon on wiki_starship: range too wide
- seldon on wiki_synthetic_diamond: range too wide
- seldon on wiki_vr: range too narrow
- seldon-laws on aapl: range too wide
- seldon-laws on amzn: range too wide
- seldon-laws on bitcoin: range too narrow
- seldon-laws on cocoa: range too wide
- seldon-laws on copper: range too narrow
- seldon-laws on corn: worse than no change
- seldon-laws on dis: range too wide
- seldon-laws on jpm: worse than no change
- seldon-laws on msci_world: range too narrow
- seldon-laws on msci_world: worse than no change
- seldon-laws on msft: range too narrow
- seldon-laws on nasdaq100: worse than no change
- seldon-laws on news_climate: range too narrow
- seldon-laws on news_composite: range too narrow
- seldon-laws on news_cyber: range too narrow
- seldon-laws on news_election: range too narrow
- seldon-laws on news_floods: range too narrow
- seldon-laws on news_housing: range too narrow
- seldon-laws on news_inflation: range too narrow
- seldon-laws on news_jobs: range too narrow
- seldon-laws on news_shortage: range too narrow
- seldon-laws on nflx: range too wide
- seldon-laws on nikkei: range too wide
- seldon-laws on nvda: range too narrow
- seldon-laws on politics_debt: range too narrow
- seldon-laws on politics_impeachment: range too narrow
- seldon-laws on politics_nuclear: range too narrow
- seldon-laws on politics_referendum: range too narrow
- seldon-laws on politics_strikes: range too narrow
- seldon-laws on rain_mexico_city: range too wide
- seldon-laws on rain_singapore: range too wide
- seldon-laws on sp500: range too narrow
- seldon-laws on sp500: worse than no change
- seldon-laws on visa: range too wide
- seldon-laws on vix: range too narrow
- seldon-laws on weather_berlin: range too narrow
- seldon-laws on weather_mumbai: range too wide
- seldon-laws on weather_world_air: range too narrow
- seldon-laws on wiki_6g: range too wide
- seldon-laws on wiki_ev: range too narrow
- seldon-laws on wiki_humanoid: range too wide
- seldon-laws on wiki_quantum: range too narrow
- seldon-laws on wiki_vr: range too narrow
- timesfm-2.5 on amd: range too wide
- timesfm-2.5 on audusd: range too wide
- timesfm-2.5 on bitcoin: range too narrow
- timesfm-2.5 on cocoa: range too wide
- timesfm-2.5 on dax: range too wide
- timesfm-2.5 on dis: range too wide
- timesfm-2.5 on gbpusd: range too wide
- timesfm-2.5 on gold: range too narrow
- timesfm-2.5 on meta: range too wide
- timesfm-2.5 on msci_world: range too narrow
- timesfm-2.5 on msci_world: worse than no change
- timesfm-2.5 on natgas: range too wide
- timesfm-2.5 on news_climate: range too narrow
- timesfm-2.5 on news_composite: range too narrow
- timesfm-2.5 on news_cyber: range too narrow
- timesfm-2.5 on news_drought: range too narrow
- timesfm-2.5 on news_earthquake: range too narrow
- timesfm-2.5 on news_election: range too narrow
- timesfm-2.5 on news_floods: range too narrow
- timesfm-2.5 on news_heatwave: range too narrow
- timesfm-2.5 on news_housing: range too narrow
- timesfm-2.5 on news_inflation: range too narrow
- timesfm-2.5 on news_jobs: range too narrow
- timesfm-2.5 on news_pandemic: range too narrow
- timesfm-2.5 on news_protest: range too narrow
- timesfm-2.5 on news_shortage: range too narrow
- timesfm-2.5 on news_space: range too wide
- timesfm-2.5 on news_war: range too narrow
- timesfm-2.5 on news_wildfire: range too narrow
- timesfm-2.5 on nflx: range too wide
- timesfm-2.5 on nvda: range too narrow
- timesfm-2.5 on politics_impeachment: range too narrow
- timesfm-2.5 on politics_referendum: range too narrow
- timesfm-2.5 on politics_strikes: range too narrow
- timesfm-2.5 on rain_dubai: range too wide
- timesfm-2.5 on rain_paris: range too wide
- timesfm-2.5 on rain_seoul: range too narrow
- timesfm-2.5 on rain_singapore: range too wide
- timesfm-2.5 on rain_sydney: range too wide
- timesfm-2.5 on sp500: range too narrow
- timesfm-2.5 on tech_composite: range too narrow
- timesfm-2.5 on weather_lagos: range too narrow
- timesfm-2.5 on weather_los_angeles: range too wide
- timesfm-2.5 on weather_singapore: range too narrow
- timesfm-2.5 on wiki_ai: range too wide
- timesfm-2.5 on wiki_crispr: range too narrow
- timesfm-2.5 on wiki_drones: range too narrow
- timesfm-2.5 on wiki_ev: range too narrow
- timesfm-2.5 on wiki_llm: range too narrow
- timesfm-2.5 on wiki_quantum: range too narrow
- timesfm-2.5 on wiki_vr: range too narrow

## 10. Volatility forecasts

Each market's volatility over the next week and month, forecast at every weekly origin from 2005-12-19 to 2026-12-01 and scored with QLIKE against the volatility that followed. Skill is against last month's volatility carried forward, on the same windows; p is a Diebold-Mariano test.

| Forecaster | Ahead | Windows | Skill | Beat it in | Typical miss | p |
|---|---|---|---|---|---|---|
| garch | 1 week | 93036 | +17.5% | 91 of 92 markets | 34% | 0.000 |
| ewma | 1 week | 93036 | +12.5% | 91 of 92 markets | 32% | 0.000 |
| timesfm-2.5 | 1 week | 804 | +11.4% | 44 of 67 markets | 32% | 0.563 |
| chronos-bolt | 1 week | 804 | +5.8% | 42 of 67 markets | 32% | 0.125 |
| last-month | 1 week | 93036 | baseline |  | 32% |  |
| radiant-core | 1 week | 804 | -4.5% | 40 of 67 markets | 36% | 0.584 |
| seldon-laws | 1 week | 804 | -5.5% | 35 of 67 markets | 31% | 0.886 |
| radiant | 1 week | 804 | -58.8% | 31 of 67 markets | 35% | 0.719 |
| seldon | 1 week | 804 | -97.4% | 22 of 67 markets | 39% | 0.364 |
| garch | 1 month | 92746 | +30.6% | 89 of 92 markets | 25% | 0.000 |
| ewma | 1 month | 92746 | +19.6% | 92 of 92 markets | 22% | 0.000 |
| timesfm-2.5 | 1 month | 804 | +3.4% | 45 of 67 markets | 23% | 0.232 |
| last-month | 1 month | 92746 | baseline |  | 24% |  |
| chronos-bolt | 1 month | 804 | -2.0% | 43 of 67 markets | 22% | 0.108 |
| radiant-core | 1 month | 804 | -23.3% | 41 of 67 markets | 26% | 0.349 |
| seldon-laws | 1 month | 804 | -28.7% | 31 of 67 markets | 27% | 0.180 |
| radiant | 1 month | 804 | -85.5% | 29 of 67 markets | 29% | 0.003 |
| seldon | 1 month | 804 | -145.9% | 25 of 67 markets | 31% | 0.001 |

Sealed volatility forecasts are in `predictions/vol_ledger.csv`, fingerprinted in `predictions/vol_seals.csv` and scored in `predictions/vol_scored.csv`.

## 11. Event odds

The chance that a news or technology series reaches, four weeks ahead, a level it reaches only one day in ten (a spike: above the 90th percentile of its last two years) or falls to a low it sees one day in ten (a lull). Odds are scored with the Brier score; skill is against climatology (10%) and against persistence (what followed days like the origin), on the same forecasts. p is a Diebold-Mariano test of the edge over climatology.

| Event | Forecaster | Forecasts | Happened | Said | Brier | vs climatology | vs persistence | p |
|---|---|---|---|---|---|---|---|---|
| lull | timesfm-2.5 | 828 | 23% | 22% | 0.1416 | +27.6% | +18.5% | 0.002 |
| lull | radiant | 828 | 23% | 22% | 0.1436 | +26.7% | +17.4% | 0.003 |
| lull | chronos-bolt | 828 | 23% | 20% | 0.1476 | +24.6% | +15.1% | 0.002 |
| lull | seldon | 828 | 23% | 21% | 0.1545 | +21.1% | +11.1% | 0.007 |
| lull | seldon-laws | 828 | 23% | 26% | 0.1604 | +18.1% | +7.7% | 0.089 |
| lull | radiant-core | 828 | 23% | 30% | 0.1651 | +15.7% | +5.0% | 0.256 |
| lull | persistence | 828 | 23% | 15% | 0.1738 | +11.2% | baseline | 0.005 |
| lull | climatology | 828 | 23% | 10% | 0.1957 | baseline | -12.6% |  |
| spike | timesfm-2.5 | 828 | 10% | 8% | 0.0759 | +18.4% | +10.3% | 0.006 |
| spike | radiant | 828 | 10% | 8% | 0.0760 | +18.4% | +10.2% | 0.008 |
| spike | chronos-bolt | 828 | 10% | 8% | 0.0765 | +17.8% | +9.6% | 0.029 |
| spike | seldon | 828 | 10% | 9% | 0.0767 | +17.6% | +9.4% | 0.034 |
| spike | persistence | 828 | 10% | 10% | 0.0846 | +9.1% | baseline | 0.006 |
| spike | seldon-laws | 828 | 10% | 15% | 0.0930 | +0.1% | -9.9% | 0.636 |
| spike | climatology | 828 | 10% | 10% | 0.0931 | baseline | -10.0% |  |
| spike | radiant-core | 828 | 10% | 16% | 0.0968 | -4.0% | -14.4% | 0.450 |

Sealed event odds are in `predictions/event_ledger.csv`, fingerprinted in `predictions/event_seals.csv` and scored in `predictions/event_scored.csv`.
