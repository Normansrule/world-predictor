# World Predictor: Seldon scorecard

_Generated 2026-12-12 with model `timesfm-2.5`. Skill = 1 - MAE(model) / MAE(naive random walk); positive is better than naive. Coverage80 should be close to 0.80 for an honest forecaster. Brier scores the probability of going up (0.25 = coin flip, lower is better). See docs/METHODOLOGY.md._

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
| markets  | auto-ets     |       93 |          7579 |         -0.000 |       0.479 |        0.768 |   0.253 |
| markets  | chronos-bolt |       93 |          7579 |         -0.023 |       0.512 |        0.801 |   0.261 |
| markets  | ensemble     |       93 |          7579 |         -0.007 |       0.508 |        0.811 |   0.252 |
| markets  | radiant      |       93 |          6047 |         -0.004 |       0.495 |        0.808 |   0.250 |
| markets  | radiant-core |       93 |          6047 |          0.001 |       0.518 |        0.758 |   0.249 |
| markets  | seldon       |       93 |          6047 |         -0.000 |       0.498 |        0.736 |   0.252 |
| markets  | seldon-laws  |       93 |          7061 |         -0.016 |       0.400 |        0.756 |   0.260 |
| markets  | timesfm-2.5  |       93 |          7579 |         -0.000 |       0.519 |        0.801 |   0.253 |
| news     | auto-ets     |       22 |          2998 |          0.123 |       0.633 |        0.652 |   0.199 |
| news     | chronos-bolt |       22 |          2998 |          0.338 |       0.759 |        0.594 |   0.156 |
| news     | ensemble     |       22 |          2998 |          0.255 |       0.761 |        0.628 |   0.155 |
| news     | radiant      |       22 |          2296 |          0.339 |       0.756 |        0.544 |   0.156 |
| news     | radiant-core |       22 |          2296 |          0.015 |       0.741 |        0.534 |   0.238 |
| news     | seldon       |       22 |          2296 |          0.334 |       0.770 |        0.611 |   0.153 |
| news     | seldon-laws  |       22 |          2800 |          0.156 |       0.761 |        0.504 |   0.177 |
| news     | timesfm-2.5  |       22 |          2998 |          0.333 |       0.756 |        0.546 |   0.156 |
| politics | auto-ets     |       18 |          1769 |         -0.021 |       0.654 |        0.833 |   0.231 |
| politics | chronos-bolt |       18 |          1769 |          0.295 |       0.771 |        0.695 |   0.190 |
| politics | ensemble     |       18 |          1769 |          0.147 |       0.736 |        0.756 |   0.194 |
| politics | radiant      |       18 |          1769 |          0.268 |       0.751 |        0.696 |   0.196 |
| politics | radiant-core |       18 |          1769 |          0.008 |       0.654 |        0.693 |   0.243 |
| politics | seldon       |       18 |          1769 |          0.299 |       0.769 |        0.695 |   0.189 |
| politics | seldon-laws  |       18 |          1769 |          0.094 |       0.742 |        0.614 |   0.209 |
| politics | timesfm-2.5  |       18 |          1769 |          0.268 |       0.752 |        0.704 |   0.195 |
| tech     | auto-ets     |       38 |          6040 |          0.000 |       0.633 |        0.915 |   0.219 |
| tech     | chronos-bolt |       38 |          6040 |          0.295 |       0.775 |        0.769 |   0.150 |
| tech     | ensemble     |       38 |          6040 |          0.241 |       0.760 |        0.902 |   0.157 |
| tech     | radiant      |       38 |          4696 |          0.294 |       0.792 |        0.742 |   0.143 |
| tech     | radiant-core |       38 |          4696 |          0.015 |       0.725 |        0.679 |   0.240 |
| tech     | seldon       |       38 |          4696 |          0.299 |       0.778 |        0.774 |   0.148 |
| tech     | seldon-laws  |       38 |          5592 |          0.245 |       0.741 |        0.740 |   0.160 |
| tech     | timesfm-2.5  |       38 |          6040 |          0.294 |       0.790 |        0.728 |   0.144 |
| weather  | auto-ets     |       43 |          3439 |          0.032 |       0.724 |        0.884 |   0.231 |
| weather  | chronos-bolt |       43 |          3439 |          0.278 |       0.766 |        0.769 |   0.222 |
| weather  | ensemble     |       43 |          3439 |          0.194 |       0.798 |        0.866 |   0.204 |
| weather  | radiant      |       43 |          3439 |          0.291 |       0.778 |        0.798 |   0.198 |
| weather  | radiant-core |       43 |          3439 |          0.000 |       0.700 |        0.875 |   0.243 |
| weather  | seldon       |       43 |          3439 |          0.278 |       0.766 |        0.771 |   0.222 |
| weather  | seldon-laws  |       43 |          3439 |          0.048 |       0.707 |        0.737 |   0.256 |
| weather  | timesfm-2.5  |       43 |          3439 |          0.291 |       0.778 |        0.797 |   0.198 |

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
| news_ai         |  5.86  | 2027-01-01    | -41.2%   | 5%              | -55.6% to -17.6%  |
| news_climate    |  0.681 | 2026-12-30    | +13.4%   | 70%             | -18.1% to +62.4%  |
| news_composite  |  0.8   | 2026-12-30    | +5.2%    | 69%             | -7.8% to +26.1%   |
| news_cyber      |  0.26  | 2026-12-30    | -73.9%   | 5%              | -86.8% to -36.6%  |
| news_drought    |  1.798 | 2027-01-03    | -71.3%   | 5%              | -77.8% to -58.8%  |
| news_earthquake |  0.856 | 2027-01-03    | -31.4%   | 19%             | -52.5% to +25.7%  |
| news_election   | 14.384 | 2027-01-03    | -70.8%   | 5%              | -77.1% to -57.1%  |
| news_energy     |  0.514 | 2027-01-03    | -44.1%   | 5%              | -65.9% to -3.2%   |
| news_famine     |  0.257 | 2027-01-03    | -46.9%   | 11%             | -68.6% to +1.9%   |
| news_floods     |  3.082 | 2027-01-03    | -57.7%   | 5%              | -68.4% to -33.5%  |
| news_heatwave   |  0.086 | 2027-01-03    | -48.8%   | 20%             | -77.1% to +55.6%  |
| news_housing    |  0.203 | 2027-01-01    | -20.4%   | 28%             | -54.3% to +29.8%  |
| news_inflation  |  4.966 | 2027-01-03    | -62.2%   | 5%              | -72.1% to -46.0%  |
| news_jobs       |  2.654 | 2027-01-03    | -70.5%   | 5%              | -76.3% to -60.0%  |
| news_outbreak   |  0.599 | 2027-01-03    | -76.5%   | 5%              | -86.1% to -54.0%  |
| news_pandemic   |  2.617 | 2027-01-01    | -38.3%   | 5%              | -49.7% to -19.3%  |
| news_protest    |  5.993 | 2027-01-03    | -68.7%   | 5%              | -77.2% to -46.6%  |
| news_shortage   |  1.876 | 2026-12-31    | -3.4%    | 38%             | -17.7% to +12.7%  |
| news_space      |  0.514 | 2027-01-03    | -60.7%   | 5%              | -75.6% to -26.2%  |
| news_strikes    |  7.62  | 2027-01-03    | -67.3%   | 5%              | -73.0% to -54.3%  |
| news_tourism    |  7.449 | 2027-01-03    | -64.4%   | 5%              | -68.7% to -56.6%  |
| news_war        |  1.541 | 2027-01-03    | -71.4%   | 5%              | -81.3% to -49.3%  |
| news_wildfire   |  1.012 | 2026-12-31    | -44.9%   | 5%              | -58.3% to -19.2%  |

![news_ai](plots/news_ai.png)
![news_climate](plots/news_climate.png)
![news_composite](plots/news_composite.png)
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
![news_outbreak](plots/news_outbreak.png)
![news_pandemic](plots/news_pandemic.png)
![news_protest](plots/news_protest.png)
![news_shortage](plots/news_shortage.png)
![news_space](plots/news_space.png)
![news_strikes](plots/news_strikes.png)
![news_tourism](plots/news_tourism.png)
![news_war](plots/news_war.png)
![news_wildfire](plots/news_wildfire.png)

### Political events

| series               |   last | target date   | median   | chance higher   | range (10%-90%)    |
|:---------------------|-------:|:--------------|:---------|:----------------|:-------------------|
| politics_border      |  0     | 2027-01-03    | +inf%    | 95%             | +inf% to +inf%     |
| politics_ceasefire   |  0.45  | 2026-12-31    | -11.1%   | 41%             | -56.3% to +97.4%   |
| politics_composite   |  0.772 | 2026-12-31    | +7.2%    | 62%             | -17.3% to +57.4%   |
| politics_corruption  |  2.825 | 2027-01-03    | -48.7%   | 5%              | -58.4% to -31.1%   |
| politics_coup        |  0.942 | 2027-01-03    | -69.8%   | 5%              | -78.5% to -45.2%   |
| politics_debt        |  0.856 | 2027-01-03    | -83.8%   | 5%              | -90.9% to -62.0%   |
| politics_hostage     |  2.483 | 2027-01-03    | -89.2%   | 5%              | -92.6% to -77.4%   |
| politics_immigration |  1.342 | 2026-12-30    | +2.0%    | 53%             | -25.0% to +51.8%   |
| politics_impeachment |  0.593 | 2027-01-01    | -61.7%   | 5%              | -75.4% to -28.6%   |
| politics_nato        |  0.96  | 2026-12-31    | -17.1%   | 33%             | -47.3% to +50.0%   |
| politics_nuclear     |  0.13  | 2026-12-31    | +36.5%   | 73%             | -27.7% to +219.8%  |
| politics_referendum  |  0.685 | 2027-01-03    | -58.9%   | 5%              | -74.4% to -19.3%   |
| politics_resign      |  2.14  | 2027-01-03    | -58.3%   | 5%              | -69.3% to -28.5%   |
| politics_sanctions   |  1.764 | 2027-01-01    | -38.4%   | 5%              | -55.5% to -7.8%    |
| politics_strikes     |  0.089 | 2027-01-01    | -18.0%   | 38%             | -66.1% to +103.2%  |
| politics_summits     |  0.016 | 2027-01-01    | +67.9%   | 60%             | -169.1% to +779.2% |
| politics_tariffs     |  1.798 | 2027-01-03    | -45.3%   | 5%              | -60.3% to -6.8%    |
| politics_un          |  0.908 | 2026-12-31    | -5.6%    | 41%             | -31.1% to +46.1%   |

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
| aapl         |   351.9   | 2027-01-06    | +1.4%    | 62%             | -4.9% to +6.2%    |
| adbe         |   219.37  | 2027-01-06    | +1.5%    | 56%             | -14.5% to +19.1%  |
| amd          |   419.36  | 2027-01-06    | -2.6%    | 45%             | -23.9% to +30.0%  |
| amzn         |   257.22  | 2027-01-06    | -0.4%    | 47%             | -9.4% to +7.8%    |
| asml         |  1337.77  | 2027-01-06    | -1.0%    | 47%             | -15.8% to +18.0%  |
| audusd       |     0.657 | 2027-01-06    | +0.1%    | 51%             | -3.0% to +3.5%    |
| avgo         |   309.45  | 2027-01-06    | +1.8%    | 56%             | -14.4% to +22.6%  |
| ba           |   163.795 | 2027-01-06    | +1.2%    | 54%             | -12.6% to +17.1%  |
| bitcoin      | 46791.5   | 2027-01-05    | +1.7%    | 53%             | -25.4% to +35.9%  |
| brk          |   576.02  | 2027-01-06    | -0.4%    | 46%             | -6.1% to +6.5%    |
| cat          |   556.63  | 2027-01-06    | +0.8%    | 52%             | -18.1% to +25.1%  |
| cattle       |   217.675 | 2027-01-06    | +1.2%    | 60%             | -4.8% to +6.7%    |
| cocoa        |  5365     | 2027-01-06    | -0.9%    | 47%             | -17.6% to +19.8%  |
| coffee       |   265.4   | 2027-01-06    | -2.0%    | 43%             | -15.2% to +14.8%  |
| copper       |     5.581 | 2027-01-06    | -0.4%    | 48%             | -10.9% to +11.0%  |
| corn         |   456     | 2027-01-06    | +0.9%    | 56%             | -7.0% to +11.3%   |
| cost         |  1089.14  | 2027-01-06    | -0.5%    | 46%             | -7.4% to +6.9%    |
| cotton       |    88.71  | 2027-01-06    | -0.1%    | 50%             | -11.0% to +11.5%  |
| crm          |   183.79  | 2027-01-06    | +1.4%    | 54%             | -15.9% to +22.2%  |
| cvx          |   212.03  | 2027-01-06    | -0.3%    | 48%             | -9.3% to +6.9%    |
| dax          | 25831.9   | 2027-01-06    | +0.8%    | 60%             | -3.7% to +4.8%    |
| dis          |   132.845 | 2027-01-06    | -2.9%    | 33%             | -13.6% to +5.7%   |
| ethereum     |  1421.45  | 2027-01-05    | -0.2%    | 50%             | -27.4% to +45.6%  |
| eurusd       |     1.085 | 2027-01-06    | -0.3%    | 44%             | -2.5% to +2.7%    |
| ftse         | 10972.3   | 2027-01-06    | +0.5%    | 58%             | -3.0% to +3.4%    |
| gbpusd       |     1.299 | 2027-01-06    | +0.0%    | 50%             | -2.1% to +2.2%    |
| ge           |   328.26  | 2027-01-06    | -0.2%    | 49%             | -12.1% to +12.0%  |
| gold         |  3807.2   | 2027-01-06    | +0.2%    | 51%             | -8.1% to +11.0%   |
| googl        |   286.92  | 2027-01-06    | +0.5%    | 52%             | -12.9% to +14.9%  |
| hd           |   350.24  | 2027-01-06    | -0.7%    | 46%             | -9.7% to +8.5%    |
| heating_oil  |     3.403 | 2027-01-06    | -1.8%    | 44%             | -18.0% to +19.6%  |
| hsi          | 22552.8   | 2027-01-06    | -0.1%    | 49%             | -7.7% to +8.4%    |
| ibm          |   275.665 | 2027-01-06    | -2.7%    | 41%             | -17.5% to +13.9%  |
| intc         |    54.62  | 2027-01-06    | -3.4%    | 44%             | -29.6% to +45.0%  |
| jpm          |   312.475 | 2027-01-06    | +1.1%    | 58%             | -6.9% to +8.8%    |
| ko           |    96.275 | 2027-01-06    | +0.2%    | 51%             | -5.9% to +6.8%    |
| lly          |  1441.2   | 2027-01-06    | +0.3%    | 52%             | -9.7% to +9.8%    |
| ma           |   675.54  | 2027-01-06    | -0.1%    | 49%             | -6.2% to +5.8%    |
| mcd          |   282.393 | 2027-01-06    | +0.3%    | 52%             | -7.1% to +7.4%    |
| meta         |   663.61  | 2027-01-06    | +0.5%    | 52%             | -12.8% to +14.3%  |
| msci_world   |   197.15  | 2027-01-06    | +2.6%    | 75%             | -2.8% to +6.7%    |
| msft         |   468.8   | 2027-01-06    | -2.4%    | 39%             | -14.3% to +7.9%   |
| nasdaq100    | 26618.5   | 2027-01-06    | +3.4%    | 68%             | -6.7% to +11.7%   |
| natgas       |     3.626 | 2027-01-06    | +0.4%    | 51%             | -18.1% to +28.0%  |
| nflx         |    59.91  | 2027-01-06    | -2.4%    | 41%             | -16.6% to +14.6%  |
| nikkei       | 59623.4   | 2027-01-05    | +1.2%    | 56%             | -9.4% to +12.2%   |
| nke          |    34.465 | 2027-01-06    | -2.0%    | 42%             | -15.4% to +13.3%  |
| nvda         |   131.595 | 2027-01-06    | -0.8%    | 49%             | -30.5% to +30.6%  |
| nvo          |    41.2   | 2027-01-06    | +0.4%    | 52%             | -12.2% to +15.7%  |
| oats         |   384.25  | 2027-01-06    | -3.2%    | 37%             | -15.2% to +10.3%  |
| oil_brent    |    90.1   | 2027-01-06    | +0.5%    | 52%             | -13.2% to +16.4%  |
| oil_wti      |    81.91  | 2027-01-06    | -0.1%    | 50%             | -12.6% to +15.4%  |
| orange_juice |   129.5   | 2027-01-06    | +2.0%    | 61%             | -9.4% to +19.1%   |
| orcl         |    95.995 | 2027-01-06    | -1.4%    | 46%             | -21.0% to +23.1%  |
| palladium    |   938.5   | 2027-01-06    | -1.0%    | 46%             | -13.5% to +14.5%  |
| pep          |   136.78  | 2027-01-06    | -0.8%    | 44%             | -7.9% to +6.6%    |
| pfe          |    29.235 | 2027-01-06    | +0.3%    | 53%             | -6.6% to +8.0%    |
| pg           |   176.79  | 2027-01-06    | -0.3%    | 46%             | -6.6% to +4.2%    |
| platinum     |  1337.8   | 2027-01-06    | -1.1%    | 44%             | -11.2% to +11.9%  |
| qcom         |   156.68  | 2027-01-06    | +1.7%    | 56%             | -12.0% to +22.0%  |
| rice         |    18.785 | 2027-01-06    | +2.1%    | 67%             | -5.8% to +6.7%    |
| sbux         |   109.005 | 2027-01-06    | -2.4%    | 30%             | -11.7% to +3.0%   |
| shop         |   149.25  | 2027-01-06    | -1.0%    | 47%             | -17.4% to +16.6%  |
| silver       |    45.43  | 2027-01-06    | -0.5%    | 48%             | -13.0% to +16.0%  |
| solana       |    59.07  | 2027-01-05    | +0.2%    | 50%             | -25.8% to +34.6%  |
| sony         |    25.955 | 2027-01-06    | +0.0%    | 50%             | -10.2% to +11.0%  |
| soybeans     |  1262.5   | 2027-01-06    | +0.1%    | 51%             | -6.3% to +7.3%    |
| sp500        |  7243.58  | 2027-01-06    | +2.9%    | 75%             | -3.3% to +7.5%    |
| sugar        |    17.47  | 2027-01-06    | +0.0%    | 50%             | -10.7% to +14.3%  |
| tlt          |    80.85  | 2027-01-06    | +1.2%    | 69%             | -1.9% to +4.2%    |
| tsla         |   358.6   | 2027-01-06    | +2.2%    | 56%             | -17.0% to +21.0%  |
| tsm          |   342.86  | 2027-01-06    | +2.6%    | 57%             | -14.9% to +22.5%  |
| uber         |    62.51  | 2027-01-06    | -0.9%    | 46%             | -13.4% to +12.3%  |
| unh          |   364.85  | 2027-01-06    | +3.0%    | 61%             | -11.1% to +19.6%  |
| ups          |   114.855 | 2027-01-06    | +2.4%    | 63%             | -8.8% to +11.7%   |
| us10y        |     4.983 | 2027-01-06    | -0.2%    | 48%             | -5.9% to +5.8%    |
| usdbrl       |     5.775 | 2027-01-06    | -0.8%    | 44%             | -6.8% to +7.7%    |
| usdcad       |     1.428 | 2027-01-06    | -0.2%    | 45%             | -1.9% to +1.8%    |
| usdchf       |     0.856 | 2027-01-06    | +0.5%    | 60%             | -2.6% to +3.1%    |
| usdinr       |    92.525 | 2027-01-06    | -0.4%    | 37%             | -2.3% to +1.4%    |
| usdjpy       |   160.784 | 2027-01-06    | +0.4%    | 61%             | -2.0% to +1.9%    |
| usdkrw       |  1320.12  | 2027-01-06    | +0.0%    | 51%             | -2.6% to +3.0%    |
| usdmxn       |    19.876 | 2027-01-06    | +0.1%    | 51%             | -4.3% to +4.9%    |
| usdsek       |    10.367 | 2027-01-06    | +0.3%    | 55%             | -3.0% to +3.3%    |
| usdsgd       |     1.294 | 2027-01-06    | +0.1%    | 54%             | -1.0% to +1.1%    |
| usdtry       |    51.042 | 2027-01-06    | +1.7%    | 95%             | +1.0% to +2.0%    |
| usdzar       |    17.439 | 2027-01-06    | -0.3%    | 44%             | -3.9% to +3.4%    |
| visa         |   435.97  | 2027-01-06    | +0.5%    | 55%             | -5.7% to +6.5%    |
| vix          |    22.68  | 2027-01-06    | -16.5%   | 22%             | -34.6% to +16.4%  |
| wheat        |   579     | 2027-01-06    | +1.1%    | 57%             | -6.8% to +12.7%   |
| wmt          |   126.32  | 2027-01-06    | +1.0%    | 57%             | -6.9% to +8.5%    |
| xom          |   162.47  | 2027-01-06    | -0.2%    | 49%             | -9.4% to +9.7%    |
| xrp          |     0.789 | 2027-01-05    | -1.5%    | 47%             | -23.6% to +37.2%  |

![aapl](plots/aapl.png)
![adbe](plots/adbe.png)
![amd](plots/amd.png)
![amzn](plots/amzn.png)
![asml](plots/asml.png)
![audusd](plots/audusd.png)
![avgo](plots/avgo.png)
![ba](plots/ba.png)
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
![gbpusd](plots/gbpusd.png)
![ge](plots/ge.png)
![gold](plots/gold.png)
![googl](plots/googl.png)
![hd](plots/hd.png)
![heating_oil](plots/heating_oil.png)
![hsi](plots/hsi.png)
![ibm](plots/ibm.png)
![intc](plots/intc.png)
![jpm](plots/jpm.png)
![ko](plots/ko.png)
![lly](plots/lly.png)
![ma](plots/ma.png)
![mcd](plots/mcd.png)
![meta](plots/meta.png)
![msci_world](plots/msci_world.png)
![msft](plots/msft.png)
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
![qcom](plots/qcom.png)
![rice](plots/rice.png)
![sbux](plots/sbux.png)
![shop](plots/shop.png)
![silver](plots/silver.png)
![solana](plots/solana.png)
![sony](plots/sony.png)
![soybeans](plots/soybeans.png)
![sp500](plots/sp500.png)
![sugar](plots/sugar.png)
![tlt](plots/tlt.png)
![tsla](plots/tsla.png)
![tsm](plots/tsm.png)
![uber](plots/uber.png)
![unh](plots/unh.png)
![ups](plots/ups.png)
![us10y](plots/us10y.png)
![usdbrl](plots/usdbrl.png)
![usdcad](plots/usdcad.png)
![usdchf](plots/usdchf.png)
![usdinr](plots/usdinr.png)
![usdjpy](plots/usdjpy.png)
![usdkrw](plots/usdkrw.png)
![usdmxn](plots/usdmxn.png)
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

| series                   |      last | target date   | median   | chance higher   | range (10%-90%)   |
|:-------------------------|----------:|:--------------|:---------|:----------------|:------------------|
| adoption_ev              |    25     | 2028-01-01    | +11.9%   | 71%             | -20.4% to +38.9%  |
| adoption_internet        |    73.6   | 2028-01-01    | +5.8%    | 79%             | -2.9% to +19.5%   |
| adoption_solar           |     8.745 | 2028-01-01    | +49.5%   | 95%             | +15.3% to +94.2%  |
| adoption_wind            |     8.539 | 2028-01-01    | +6.9%    | 73%             | -9.3% to +22.4%   |
| space_launches           |  4510     | 2028-01-01    | -37.8%   | 11%             | -68.1% to +1.7%   |
| tech_composite           |     0.825 | 2027-01-04    | -16.6%   | 12%             | -28.7% to +1.8%   |
| wiki_6g                  |   456     | 2027-01-04    | +3.6%    | 61%             | -11.5% to +33.8%  |
| wiki_agi                 |  1336     | 2027-01-04    | +0.6%    | 51%             | -17.7% to +35.2%  |
| wiki_ai                  | 13906     | 2027-01-04    | -13.1%   | 18%             | -27.7% to +7.2%   |
| wiki_ar                  |   411     | 2027-01-04    | -9.4%    | 25%             | -25.1% to +11.1%  |
| wiki_battery             |   316     | 2027-01-04    | +0.1%    | 50%             | -25.1% to +52.5%  |
| wiki_carbon_capture      |   223     | 2027-01-04    | -23.8%   | 13%             | -45.1% to +3.9%   |
| wiki_crispr              |   544     | 2027-01-04    | -10.7%   | 24%             | -28.3% to +11.5%  |
| wiki_cultured_meat       |   371     | 2027-01-04    | -9.7%    | 33%             | -30.0% to +29.0%  |
| wiki_desalination        |   287     | 2027-01-04    | -17.0%   | 22%             | -37.2% to +17.5%  |
| wiki_digital_twin        |   303     | 2027-01-04    | -15.1%   | 15%             | -34.9% to +3.8%   |
| wiki_drones              |   971     | 2027-01-04    | -7.3%    | 28%             | -20.7% to +12.8%  |
| wiki_ebike               |    86     | 2027-01-04    | -37.5%   | 5%              | -59.3% to -7.1%   |
| wiki_ev                  |   363     | 2027-01-04    | -6.7%    | 30%             | -22.0% to +14.5%  |
| wiki_exoskeleton         |   116     | 2027-01-04    | -0.8%    | 46%             | -18.8% to +23.0%  |
| wiki_fusion              |   731     | 2027-01-04    | -16.8%   | 19%             | -32.6% to +10.8%  |
| wiki_gene_therapy        |   199     | 2027-01-04    | -34.0%   | 5%              | -48.9% to -10.7%  |
| wiki_geothermal          |   246     | 2027-01-04    | -16.1%   | 19%             | -36.7% to +8.7%   |
| wiki_heat_pump           |   491     | 2027-01-04    | +11.9%   | 74%             | -10.1% to +56.0%  |
| wiki_humanoid            |   287     | 2027-01-04    | -3.4%    | 42%             | -22.6% to +32.4%  |
| wiki_hydrogen            |   127     | 2027-01-04    | -2.2%    | 44%             | -24.7% to +33.7%  |
| wiki_lidar               |   762     | 2027-01-04    | -8.7%    | 25%             | -23.6% to +10.4%  |
| wiki_llm                 |  3130     | 2027-01-04    | -10.9%   | 18%             | -23.8% to +5.9%   |
| wiki_microplastics       |   241     | 2027-01-04    | -3.8%    | 39%             | -21.8% to +24.9%  |
| wiki_mrna                |   244     | 2027-01-04    | -23.1%   | 17%             | -41.2% to +12.1%  |
| wiki_neuralink           |   980     | 2027-01-04    | -8.0%    | 37%             | -28.9% to +54.0%  |
| wiki_perovskite          |   204     | 2027-01-04    | -26.9%   | 13%             | -46.6% to +3.9%   |
| wiki_quantum             |  3738     | 2027-01-04    | -49.9%   | 5%              | -61.9% to -21.1%  |
| wiki_self_driving        |   401     | 2027-01-04    | -9.5%    | 28%             | -28.1% to +14.7%  |
| wiki_semaglutide         |  1415     | 2027-01-04    | -16.0%   | 20%             | -32.5% to +12.7%  |
| wiki_smr                 |   350     | 2027-01-04    | -6.7%    | 35%             | -29.7% to +25.5%  |
| wiki_solid_state_battery |   316     | 2027-01-04    | +0.1%    | 50%             | -25.1% to +52.5%  |
| wiki_space_tourism       |   110     | 2027-01-04    | -1.4%    | 46%             | -24.8% to +32.4%  |
| wiki_starlink            |  2119     | 2027-01-04    | +3.1%    | 55%             | -22.7% to +68.3%  |
| wiki_starship            |  1833     | 2027-01-04    | -13.3%   | 34%             | -33.1% to +69.1%  |
| wiki_synthetic_diamond   |   342     | 2027-01-04    | -9.2%    | 31%             | -28.4% to +22.1%  |
| wiki_vertical_farming    |   199     | 2027-01-04    | -39.0%   | 5%              | -52.2% to -18.8%  |
| wiki_vr                  |   588     | 2027-01-04    | -20.6%   | 5%              | -34.9% to -2.0%   |

![adoption_ev](plots/adoption_ev.png)
![adoption_internet](plots/adoption_internet.png)
![adoption_solar](plots/adoption_solar.png)
![adoption_wind](plots/adoption_wind.png)
![space_launches](plots/space_launches.png)
![tech_composite](plots/tech_composite.png)
![wiki_6g](plots/wiki_6g.png)
![wiki_agi](plots/wiki_agi.png)
![wiki_ai](plots/wiki_ai.png)
![wiki_ar](plots/wiki_ar.png)
![wiki_battery](plots/wiki_battery.png)
![wiki_carbon_capture](plots/wiki_carbon_capture.png)
![wiki_crispr](plots/wiki_crispr.png)
![wiki_cultured_meat](plots/wiki_cultured_meat.png)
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
![wiki_solid_state_battery](plots/wiki_solid_state_battery.png)
![wiki_space_tourism](plots/wiki_space_tourism.png)
![wiki_starlink](plots/wiki_starlink.png)
![wiki_starship](plots/wiki_starship.png)
![wiki_synthetic_diamond](plots/wiki_synthetic_diamond.png)
![wiki_vertical_farming](plots/wiki_vertical_farming.png)
![wiki_vr](plots/wiki_vr.png)

### Weather and the planet

| series               |   last | target date   | median   | chance higher   | range (10%-90%)     |
|:---------------------|-------:|:--------------|:---------|:----------------|:--------------------|
| quakes_m45           | 13     | 2026-12-21    | +26.1%   | 76%             | -17.8% to +106.0%   |
| rain_berlin          |  0.1   | 2026-12-21    | +32.2%   | 52%             | -346.6% to +3376.2% |
| rain_cape_town       |  0     | 2026-12-19    | +inf%    | 53%             | -inf% to +inf%      |
| rain_dubai           |  0     | 2026-12-21    | +inf%    | 52%             | -inf% to +inf%      |
| rain_lagos           |  0     | 2026-12-21    | +inf%    | 86%             | -inf% to +inf%      |
| rain_london          |  0     | 2026-12-21    | +inf%    | 57%             | -inf% to +inf%      |
| rain_los_angeles     |  0     | 2026-12-21    | +inf%    | 67%             | -inf% to +inf%      |
| rain_madrid          |  0     | 2026-12-21    | +inf%    | 54%             | -inf% to +inf%      |
| rain_mexico_city     |  0.1   | 2026-12-21    | +74.8%   | 95%             | +54.6% to +1529.9%  |
| rain_mumbai          |  0     | 2026-12-21    | +inf%    | 51%             | -inf% to +inf%      |
| rain_new_delhi       |  0     | 2026-12-21    | +inf%    | 71%             | -inf% to +inf%      |
| rain_new_york        | 14.8   | 2026-12-21    | -98.1%   | 5%              | -104.2% to -43.4%   |
| rain_paris           |  0     | 2026-12-21    | +inf%    | 57%             | -inf% to +inf%      |
| rain_sao_paulo       | 19.1   | 2026-12-21    | -68.6%   | 15%             | -106.8% to +18.2%   |
| rain_seoul           | 18.5   | 2026-12-21    | -99.8%   | 5%              | -100.3% to -75.3%   |
| rain_singapore       |  5.3   | 2026-12-19    | +2.1%    | 51%             | -126.0% to +323.6%  |
| rain_sydney          |  1.2   | 2026-12-21    | -58.9%   | 40%             | -154.4% to +473.8%  |
| rain_tokyo           |  4.7   | 2026-12-21    | -92.8%   | 15%             | -93.7% to +42.1%    |
| rain_toronto         | 13.3   | 2026-12-21    | -98.9%   | 5%              | -102.1% to -60.4%   |
| weather_arctic_ice   | 10.283 | 2026-12-21    | +12.5%   | 95%             | +9.6% to +16.4%     |
| weather_berlin       |  1.1   | 2026-12-21    | +137.8%  | 67%             | -239.6% to +603.9%  |
| weather_buenos_aires | 30.8   | 2026-12-21    | -6.0%    | 31%             | -21.3% to +8.7%     |
| weather_cairo        | 18.4   | 2026-12-21    | +13.6%   | 88%             | -0.8% to +31.5%     |
| weather_cape_town    | 25     | 2026-12-19    | +2.1%    | 56%             | -13.8% to +26.9%    |
| weather_dubai        | 28.5   | 2026-12-21    | -9.6%    | 11%             | -17.8% to +0.3%     |
| weather_lagos        | 32.7   | 2026-12-21    | -2.7%    | 18%             | -6.9% to +1.0%      |
| weather_london       |  8.6   | 2026-12-21    | -8.5%    | 40%             | -45.5% to +37.4%    |
| weather_los_angeles  | 19.5   | 2026-12-21    | +4.4%    | 59%             | -17.6% to +31.4%    |
| weather_madrid       | 12.9   | 2026-12-21    | -22.3%   | 15%             | -47.0% to +5.1%     |
| weather_mexico_city  | 21.7   | 2026-12-21    | -0.1%    | 50%             | -15.3% to +11.0%    |
| weather_mumbai       | 33.2   | 2026-12-21    | +0.3%    | 52%             | -6.7% to +7.2%      |
| weather_nairobi      | 23.8   | 2026-12-21    | +10.0%   | 86%             | -1.6% to +20.0%     |
| weather_new_delhi    | 21.5   | 2026-12-21    | -5.5%    | 28%             | -20.4% to +6.3%     |
| weather_new_york     | 19.5   | 2026-12-21    | -62.6%   | 5%              | -99.9% to -24.2%    |
| weather_paris        |  0.7   | 2026-12-21    | +818.7%  | 95%             | +192.5% to +1556.2% |
| weather_sao_paulo    | 25.6   | 2026-12-21    | +7.2%    | 69%             | -12.3% to +24.2%    |
| weather_seoul        | 10.3   | 2026-12-21    | -52.3%   | 5%              | -108.2% to -3.4%    |
| weather_singapore    | 33.6   | 2026-12-21    | -4.2%    | 5%              | -10.9% to -0.1%     |
| weather_sydney       | 22.6   | 2026-12-21    | +16.8%   | 81%             | -6.2% to +48.3%     |
| weather_tokyo        | 14.1   | 2026-12-21    | -16.7%   | 26%             | -50.5% to +15.9%    |
| weather_toronto      | 11.6   | 2026-12-21    | -76.0%   | 5%              | -127.3% to -23.7%   |
| weather_world_air    | 14.044 | 2026-12-16    | -2.6%    | 5%              | -4.9% to -0.9%      |
| weather_world_sea    | 21     | 2026-12-05    | +0.0%    | 54%             | -0.2% to +0.2%      |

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
![weather_berlin](plots/weather_berlin.png)
![weather_buenos_aires](plots/weather_buenos_aires.png)
![weather_cairo](plots/weather_cairo.png)
![weather_cape_town](plots/weather_cape_town.png)
![weather_dubai](plots/weather_dubai.png)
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
| auto-ets | 21825 | 22 | -0.0% | 81% | 55% | 0.239 |
| chronos-bolt | 21825 | 22 | +12.6% | 72% | 68% | 0.199 |
| ensemble | 21825 | 22 | +8.6% | 80% | 66% | 0.200 |
| radiant | 18247 | 16 | +8.7% | 73% | 69% | 0.192 |
| radiant-core | 18247 | 16 | +0.3% | 71% | 64% | 0.241 |
| seldon | 18247 | 16 | +4.2% | 72% | 68% | 0.197 |
| seldon-laws | 20661 | 20 | +2.3% | 69% | 60% | 0.215 |
| timesfm-2.5 | 21825 | 22 | +10.9% | 71% | 68% | 0.196 |

**Is timesfm-2.5 really better than "no change"?** A Diebold-Mariano test on the weekly batches (Newey-West variance, as the batches' horizons overlap, with the Harvey-Leybourne-Newbold small-sample correction and Student's t):

- All areas: better than no change (p = 0.00)
- Stock and value markets: not distinguishable from no change (p = 0.28)
- World events in the news: better than no change (p = 0.00)
- Political events: better than no change (p = 0.01)
- New technologies: better than no change (p = 0.00)
- Weather and the planet: better than no change (p = 0.00)

**Drift alarms** (forecasts due in the last 13 weeks): 638 raised. Every forecaster is tested on every series at once, so alarms must pass a Benjamini-Hochberg false-discovery cut of 5%.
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
- auto-ets on rain_berlin: edge lost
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
- auto-ets on weather_mumbai: range too wide
- auto-ets on weather_new_delhi: range too wide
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
- chronos-bolt on wiki_hydrogen: range too wide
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
- ensemble on weather_toronto: edge lost
- ensemble on weather_world_sea: edge lost
- ensemble on wiki_6g: range too wide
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
- radiant-core on wiki_6g: range too wide
- radiant-core on wiki_cultured_meat: edge lost
- radiant-core on wiki_neuralink: range too wide
- radiant-core on wiki_synthetic_diamond: range too wide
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
- seldon on wiki_hydrogen: range too wide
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
- seldon-laws on soybeans: range too wide
- seldon-laws on sugar: edge lost
- seldon-laws on usdinr: edge lost
- seldon-laws on usdjpy: edge lost
- seldon-laws on usdkrw: range too wide
- seldon-laws on usdmxn: range too wide
- seldon-laws on weather_berlin: edge lost
- seldon-laws on weather_new_delhi: edge lost
- seldon-laws on weather_seoul: range too wide
- seldon-laws on wiki_6g: range too wide
- seldon-laws on wiki_6g: edge lost
- seldon-laws on wiki_agi: edge lost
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
- auto-ets on wiki_battery: range too wide
- auto-ets on wiki_crispr: range too wide
- auto-ets on wiki_crispr: worse than no change
- auto-ets on wiki_cultured_meat: range too wide
- auto-ets on wiki_drones: range too wide
- auto-ets on wiki_fusion: range too wide
- auto-ets on wiki_gene_therapy: range too wide
- auto-ets on wiki_humanoid: range too wide
- auto-ets on wiki_llm: range too wide
- auto-ets on wiki_smr: range too wide
- auto-ets on wiki_solid_state_battery: range too wide
- auto-ets on wiki_space_tourism: range too wide
- auto-ets on wiki_starship: range too wide
- chronos-bolt on amd: range too wide
- chronos-bolt on amzn: range too wide
- chronos-bolt on audusd: range too wide
- chronos-bolt on audusd: worse than no change
- chronos-bolt on bitcoin: range too narrow
- chronos-bolt on copper: range too narrow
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
- chronos-bolt on news_pandemic: range too narrow
- chronos-bolt on news_protest: range too narrow
- chronos-bolt on news_war: range too narrow
- chronos-bolt on news_wildfire: range too narrow
- chronos-bolt on nflx: range too wide
- chronos-bolt on nvda: range too narrow
- chronos-bolt on politics_impeachment: range too narrow
- chronos-bolt on politics_nato: range too wide
- chronos-bolt on politics_referendum: range too narrow
- chronos-bolt on politics_strikes: range too narrow
- chronos-bolt on quakes_m45: range too narrow
- chronos-bolt on rain_lagos: range too narrow
- chronos-bolt on rain_new_delhi: range too wide
- chronos-bolt on rain_new_delhi: worse than no change
- chronos-bolt on rain_paris: range too wide
- chronos-bolt on tech_composite: range too narrow
- chronos-bolt on weather_lagos: range too narrow
- chronos-bolt on weather_los_angeles: range too wide
- chronos-bolt on weather_new_delhi: range too wide
- chronos-bolt on weather_singapore: range too narrow
- chronos-bolt on weather_world_sea: range too wide
- chronos-bolt on weather_world_sea: worse than no change
- chronos-bolt on wiki_ai: range too wide
- chronos-bolt on wiki_ar: range too wide
- chronos-bolt on wiki_battery: range too wide
- chronos-bolt on wiki_ev: range too narrow
- chronos-bolt on wiki_fusion: range too wide
- chronos-bolt on wiki_llm: range too narrow
- chronos-bolt on wiki_quantum: range too narrow
- chronos-bolt on wiki_self_driving: range too wide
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
- ensemble on nflx: worse than no change
- ensemble on nvda: range too narrow
- ensemble on politics_ceasefire: range too wide
- ensemble on politics_nato: range too wide
- ensemble on politics_sanctions: range too wide
- ensemble on politics_un: range too wide
- ensemble on quakes_m45: range too wide
- ensemble on rain_paris: range too wide
- ensemble on rain_sydney: range too wide
- ensemble on sp500: range too narrow
- ensemble on tech_composite: range too wide
- ensemble on weather_london: range too wide
- ensemble on weather_new_delhi: range too wide
- ensemble on weather_new_york: range too wide
- ensemble on weather_sao_paulo: range too wide
- ensemble on weather_singapore: range too narrow
- ensemble on weather_world_sea: range too wide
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
- ensemble on wiki_hydrogen: range too wide
- ensemble on wiki_self_driving: range too wide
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
- radiant on politics_nato: range too wide
- radiant on politics_referendum: range too narrow
- radiant on politics_strikes: range too narrow
- radiant on rain_new_delhi: range too wide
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
- radiant on wiki_hydrogen: range too wide
- radiant on wiki_quantum: range too narrow
- radiant on wiki_self_driving: range too wide
- radiant on wiki_starship: range too wide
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
- radiant-core on sp500: range too narrow
- radiant-core on tech_composite: range too narrow
- radiant-core on tlt: range too wide
- radiant-core on usdjpy: worse than no change
- radiant-core on visa: range too wide
- radiant-core on vix: range too narrow
- radiant-core on weather_new_delhi: range too wide
- radiant-core on weather_world_sea: range too wide
- radiant-core on wiki_ai: range too narrow
- radiant-core on wiki_ev: range too narrow
- radiant-core on wiki_llm: range too narrow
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
- seldon on news_war: range too narrow
- seldon on news_wildfire: range too narrow
- seldon on nvda: range too narrow
- seldon on platinum: range too wide
- seldon on politics_impeachment: range too narrow
- seldon on politics_nato: range too wide
- seldon on politics_referendum: range too narrow
- seldon on politics_strikes: range too narrow
- seldon on rain_lagos: range too narrow
- seldon on rain_new_delhi: range too wide
- seldon on rain_new_delhi: worse than no change
- seldon on rain_paris: range too wide
- seldon on silver: range too narrow
- seldon on sp500: range too narrow
- seldon on vix: range too narrow
- seldon on weather_lagos: range too narrow
- seldon on weather_los_angeles: range too wide
- seldon on weather_new_delhi: range too wide
- seldon on weather_singapore: range too narrow
- seldon on wiki_ai: range too wide
- seldon on wiki_ar: range too wide
- seldon on wiki_ev: range too narrow
- seldon on wiki_humanoid: range too wide
- seldon on wiki_quantum: range too narrow
- seldon on wiki_self_driving: range too wide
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
- seldon-laws on weather_mumbai: range too wide
- seldon-laws on weather_world_air: range too narrow
- seldon-laws on wiki_ev: range too narrow
- seldon-laws on wiki_humanoid: range too wide
- seldon-laws on wiki_llm: range too narrow
- seldon-laws on wiki_quantum: range too narrow
- seldon-laws on wiki_self_driving: range too wide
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
- timesfm-2.5 on politics_nato: range too wide
- timesfm-2.5 on politics_referendum: range too narrow
- timesfm-2.5 on politics_strikes: range too narrow
- timesfm-2.5 on rain_new_delhi: range too wide
- timesfm-2.5 on rain_seoul: range too narrow
- timesfm-2.5 on rain_singapore: range too wide
- timesfm-2.5 on rain_sydney: range too wide
- timesfm-2.5 on sp500: range too narrow
- timesfm-2.5 on tech_composite: range too narrow
- timesfm-2.5 on weather_lagos: range too narrow
- timesfm-2.5 on weather_los_angeles: range too wide
- timesfm-2.5 on weather_singapore: range too narrow
- timesfm-2.5 on wheat: range too narrow
- timesfm-2.5 on wiki_ai: range too wide
- timesfm-2.5 on wiki_crispr: range too narrow
- timesfm-2.5 on wiki_drones: range too narrow
- timesfm-2.5 on wiki_ev: range too narrow
- timesfm-2.5 on wiki_hydrogen: range too wide
- timesfm-2.5 on wiki_llm: range too narrow
- timesfm-2.5 on wiki_quantum: range too narrow
- timesfm-2.5 on wiki_self_driving: range too wide
- timesfm-2.5 on wiki_starship: range too wide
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
