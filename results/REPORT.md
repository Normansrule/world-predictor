# World Predictor: Seldon scorecard

_Generated 2026-12-01 with model `timesfm-2.5`. Skill = 1 - MAE(model) / MAE(naive random walk); positive is better than naive. Coverage80 should be close to 0.80 for an honest forecaster. Brier scores the probability of going up (0.25 = coin flip, lower is better). See docs/METHODOLOGY.md._

## In plain English

- timesfm-2.5 beat the simple guess "tomorrow looks like today" in 4 of 5 areas: world news (13% less error), politics (11% less error), technology (41% less error), the weather (18% less error).
- Seldon, our own forecaster (crowd laws with timesfm-2.5 as one voter), won 1 of 5 areas (markets) against timesfm-2.5, with lower error on 18 of 53 series and higher on 35.
- Hari Seldon's bet held here: big aggregates such as indices and averages were easier to predict than single stocks or topics (12% vs 12% skill).
- In world news, its edge lasts up to about 28 days ahead.
- In politics, its edge lasts up to about 28 days ahead.
- In markets, it had no edge at any distance ahead.
- In technology, its edge lasts up to about 28 days ahead.
- In the weather, its edge lasts up to about 14 days ahead.
- When it gave 70% or more odds of a rise, the rise really happened 83% of the time (122 forecasts).

![Replay of past forecasts against what really happened](plots/replay.gif)

_Each frame is a forecast made in the past: the orange band is what the model expected, the dark dots are what really happened._

## Seldon vs timesfm-2.5: the duel

Seldon is this project's own forecaster (`src/psychohistory/seldon.py`): four laws of crowd behaviour (inertia, drift, momentum, reversion, on top of the weekly rhythm), a behavioural core, "no change" and Chronos-Bolt, each voter's weight learned per area from finished windows only. Since November 2026 TimesFM is not one of its voters, so Seldon is a second opinion, not a copy. It forecasts the same windows as TimesFM and is scored by the same code. A series is won by whichever had the lower average error there; an exact tie is a tie. Skill is against "no change" (positive is better); range skill scores the whole 80% range (pinball loss).

**The full Seldon** (crowd laws and TimesFM in one council)

| Area | Series | Seldon won | TimesFM won | Seldon's error vs TimesFM | Skill: TimesFM / Seldon | Range skill: TimesFM / Seldon | In 80% range: TimesFM / Seldon | Winner |
|---|---|---|---|---|---|---|---|---|
| Stock and value markets | 15 | 8 | 7 | -1% | -2% / -0% | +2% / +1% | 83% / 76% | Seldon |
| World events in the news | 6 | 1 | 5 | +3% | +13% / +8% | +13% / +10% | 78% / 78% | timesfm-2.5 |
| Political events | 7 | 2 | 5 | +3% | +11% / +11% | +15% / +12% | 80% / 80% | timesfm-2.5 |
| New technologies | 16 | 5 | 11 | +1% | +41% / +35% | +40% / +38% | 72% / 75% | timesfm-2.5 |
| Weather and the planet | 9 | 2 | 7 | +20% | +18% / +17% | +18% / +17% | 80% / 78% | timesfm-2.5 |
| **All areas** | 53 | 18 | 35 | +4% | +12% / +9% | +15% / +11% | 78% / 77% | timesfm-2.5 |

**The crowd laws alone** (`seldon-laws`, no TimesFM vote)

| Area | Series | Laws won | TimesFM won | Laws' error vs TimesFM | Skill: TimesFM / Laws | Range skill: TimesFM / Laws | In 80% range: TimesFM / Laws | Winner |
|---|---|---|---|---|---|---|---|---|
| Stock and value markets | 15 | 5 | 10 | +1% | -2% / -2% | +2% / -1% | 83% / 82% | timesfm-2.5 |
| World events in the news | 6 | 2 | 4 | +4% | +13% / +7% | +13% / +7% | 78% / 78% | timesfm-2.5 |
| Political events | 7 | 0 | 7 | +7% | +11% / +8% | +15% / +11% | 80% / 81% | timesfm-2.5 |
| New technologies | 16 | 2 | 14 | +24% | +41% / +23% | +40% / +25% | 72% / 70% | timesfm-2.5 |
| Weather and the planet | 9 | 1 | 8 | +59% | +18% / +8% | +18% / +6% | 80% / 74% | timesfm-2.5 |
| **All areas** | 53 | 10 | 43 | +19% | +12% / +7% | +15% / +9% | 78% / 76% | timesfm-2.5 |

## 1. Can the future be predicted?

![Skill by domain](plots/skill_by_domain.png)

- **World events in the news**: timesfm-2.5 beats the naive baseline (13% less error).
- **Political events**: timesfm-2.5 beats the naive baseline (11% less error).
- **Stock and value markets**: timesfm-2.5 about the same as the naive baseline.
- **New technologies**: timesfm-2.5 beats the naive baseline (41% less error).
- **Weather and the planet**: timesfm-2.5 beats the naive baseline (18% less error).

| domain   | model        |   series |   median_skill |   median_mase |   direction |   coverage80 |   brier |
|:---------|:-------------|---------:|---------------:|--------------:|------------:|-------------:|--------:|
| markets  | auto-ets     |       15 |         -0.007 |         3.813 |       0.465 |        0.835 |   0.256 |
| markets  | chronos-bolt |       15 |         -0.062 |         3.904 |       0.526 |        0.811 |   0.261 |
| markets  | drift        |       15 |         -0.014 |         3.643 |       0.526 |        0.697 |   0.265 |
| markets  | ensemble     |       15 |         -0.013 |         3.553 |       0.537 |        0.844 |   0.247 |
| markets  | mean         |       15 |         -1.017 |         7.704 |       0.508 |        0.511 |   0.360 |
| markets  | naive        |       15 |          0.000 |         3.786 |     nan     |        0.702 |   0.250 |
| markets  | radiant      |       15 |         -0.008 |         3.801 |       0.446 |        0.782 |   0.251 |
| markets  | radiant-core |       15 |         -0.003 |         3.791 |       0.474 |        0.846 |   0.251 |
| markets  | seldon       |       15 |         -0.003 |         3.798 |       0.407 |        0.763 |   0.251 |
| markets  | seldon-laws  |       15 |         -0.016 |         3.795 |       0.537 |        0.820 |   0.250 |
| markets  | timesfm-2.5  |       15 |         -0.016 |         3.692 |       0.518 |        0.830 |   0.245 |
| news     | auto-ets     |        6 |         -0.059 |         1.444 |       0.472 |        0.911 |   0.272 |
| news     | chronos-bolt |        6 |          0.082 |         1.269 |       0.653 |        0.739 |   0.224 |
| news     | drift        |        6 |         -0.007 |         1.382 |       0.528 |        0.860 |   0.255 |
| news     | ensemble     |        6 |          0.117 |         1.262 |       0.583 |        0.855 |   0.245 |
| news     | mean         |        6 |         -0.103 |         1.546 |       0.597 |        0.655 |   0.243 |
| news     | naive        |        6 |          0.000 |         1.371 |     nan     |        0.865 |   0.250 |
| news     | radiant      |        6 |          0.142 |         1.291 |       0.667 |        0.792 |   0.218 |
| news     | radiant-core |        6 |          0.029 |         1.346 |       0.611 |        0.792 |   0.245 |
| news     | seldon       |        6 |          0.084 |         1.302 |       0.611 |        0.782 |   0.231 |
| news     | seldon-laws  |        6 |          0.067 |         1.321 |       0.597 |        0.777 |   0.231 |
| news     | timesfm-2.5  |        6 |          0.130 |         1.286 |       0.653 |        0.778 |   0.217 |
| politics | auto-ets     |        7 |         -0.220 |         1.758 |       0.476 |        0.961 |   0.257 |
| politics | chronos-bolt |        7 |          0.096 |         1.390 |       0.619 |        0.780 |   0.220 |
| politics | drift        |        7 |         -0.009 |         1.691 |       0.405 |        0.818 |   0.259 |
| politics | ensemble     |        7 |          0.093 |         1.460 |       0.571 |        0.921 |   0.231 |
| politics | mean         |        7 |          0.043 |         1.567 |       0.619 |        0.700 |   0.244 |
| politics | naive        |        7 |          0.000 |         1.676 |     nan     |        0.820 |   0.250 |
| politics | radiant      |        7 |          0.121 |         1.333 |       0.631 |        0.804 |   0.206 |
| politics | radiant-core |        7 |          0.021 |         1.626 |       0.607 |        0.831 |   0.241 |
| politics | seldon       |        7 |          0.111 |         1.486 |       0.607 |        0.802 |   0.237 |
| politics | seldon-laws  |        7 |          0.082 |         1.540 |       0.655 |        0.810 |   0.231 |
| politics | timesfm-2.5  |        7 |          0.114 |         1.315 |       0.643 |        0.795 |   0.202 |
| tech     | auto-ets     |       16 |         -0.447 |         2.379 |       0.620 |        0.853 |   0.219 |
| tech     | bass         |        4 |         -1.038 |        60.712 |       0.333 |        0.104 |   0.566 |
| tech     | chronos-bolt |       16 |          0.353 |         0.910 |       0.698 |        0.736 |   0.192 |
| tech     | drift        |       16 |          0.022 |         1.184 |       0.609 |        0.709 |   0.204 |
| tech     | ensemble     |       16 |          0.203 |         1.218 |       0.677 |        0.871 |   0.204 |
| tech     | mean         |       16 |          0.033 |         1.256 |       0.583 |        0.564 |   0.339 |
| tech     | naive        |       16 |          0.000 |         1.318 |     nan     |        0.707 |   0.282 |
| tech     | radiant      |       16 |          0.402 |         0.869 |       0.708 |        0.784 |   0.184 |
| tech     | radiant-core |       16 |          0.016 |         1.304 |       0.581 |        0.629 |   0.240 |
| tech     | seldon       |       16 |          0.350 |         0.907 |       0.693 |        0.749 |   0.195 |
| tech     | seldon-laws  |       16 |          0.226 |         1.003 |       0.708 |        0.699 |   0.197 |
| tech     | timesfm-2.5  |       16 |          0.414 |         0.866 |       0.677 |        0.724 |   0.194 |
| weather  | auto-ets     |        9 |          0.026 |         2.287 |       0.676 |        0.866 |   0.209 |
| weather  | chronos-bolt |        9 |          0.180 |         1.594 |       0.741 |        0.774 |   0.152 |
| weather  | drift        |        9 |         -0.008 |         2.365 |       0.315 |        0.772 |   0.258 |
| weather  | ensemble     |        9 |          0.201 |         1.706 |       0.787 |        0.892 |   0.153 |
| weather  | mean         |        9 |         -0.504 |         2.725 |       0.454 |        0.524 |   0.413 |
| weather  | naive        |        9 |          0.000 |         2.346 |     nan     |        0.788 |   0.250 |
| weather  | radiant      |        9 |          0.178 |         1.597 |       0.769 |        0.796 |   0.133 |
| weather  | radiant-core |        9 |          0.052 |         2.312 |       0.731 |        0.842 |   0.225 |
| weather  | seldon       |        9 |          0.174 |         1.747 |       0.741 |        0.784 |   0.154 |
| weather  | seldon-laws  |        9 |          0.078 |         2.143 |       0.630 |        0.737 |   0.228 |
| weather  | timesfm-2.5  |        9 |          0.178 |         1.559 |       0.769 |        0.796 |   0.136 |

## 2. Seldon's law of large numbers: aggregates vs individuals

Psychohistory only claims to work for very large populations. If that holds here, aggregate series (indices, composites, world totals) should show higher skill and lower MASE than individual ones.

| domain   | scale      | model       |   series |   median_skill |   median_mase |
|:---------|:-----------|:------------|---------:|---------------:|--------------:|
| markets  | aggregate  | timesfm-2.5 |        5 |         -0.025 |         2.707 |
| markets  | individual | timesfm-2.5 |       10 |         -0.003 |         4.192 |
| news     | aggregate  | timesfm-2.5 |        1 |          0.121 |         1.447 |
| news     | individual | timesfm-2.5 |        5 |          0.138 |         1.270 |
| politics | aggregate  | timesfm-2.5 |        1 |          0.076 |         1.315 |
| politics | individual | timesfm-2.5 |        6 |          0.121 |         1.420 |
| tech     | aggregate  | timesfm-2.5 |        5 |          0.460 |         8.692 |
| tech     | individual | timesfm-2.5 |       11 |          0.371 |         0.805 |
| weather  | aggregate  | timesfm-2.5 |        4 |          0.379 |         1.781 |
| weather  | individual | timesfm-2.5 |        5 |          0.053 |         1.559 |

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
| space_launches | tech     | 2016-01-01 |        0.000 |  16.455 |
| bitcoin        | markets  | 2026-08-18 |        0.000 |   9.848 |
| sp500          | markets  | 2026-04-13 |        0.000 |   7.544 |
| space_launches | tech     | 2013-01-01 |        0.000 |   3.874 |
| nasdaq100      | markets  | 2026-04-13 |        0.048 |  11.327 |
| xom            | markets  | 2026-01-09 |        0.095 |  12.057 |
| news_pandemic  | news     | 2026-05-01 |        0.143 |   4.976 |
| wiki_quantum   | tech     | 2025-12-09 |        0.143 |   0.983 |

## 4. Prediction ledger (true out-of-sample test)

![Time Vault track record](plots/track_record.png)

_Predictions are sealed with a date before the future happens and opened when it arrives. The left line should settle near 80%; the right line should sit below the coin-flip line._

| domain   | model        |   series |   predictions |   median_skill |   direction |   coverage80 |   brier |
|:---------|:-------------|---------:|--------------:|---------------:|------------:|-------------:|--------:|
| markets  | auto-ets     |       55 |          3523 |         -0.000 |       0.518 |        0.788 |   0.253 |
| markets  | chronos-bolt |       55 |          3523 |         -0.070 |       0.465 |        0.785 |   0.296 |
| markets  | ensemble     |       55 |          3523 |         -0.019 |       0.452 |        0.794 |   0.266 |
| markets  | radiant      |       55 |          1998 |         -0.015 |       0.455 |        0.788 |   0.257 |
| markets  | radiant-core |       55 |          1998 |          0.001 |       0.524 |        0.755 |   0.249 |
| markets  | seldon       |       55 |          1998 |         -0.001 |       0.491 |        0.742 |   0.257 |
| markets  | seldon-laws  |       55 |          3005 |         -0.013 |       0.455 |        0.717 |   0.258 |
| markets  | timesfm-2.5  |       55 |          3523 |         -0.038 |       0.432 |        0.798 |   0.265 |
| news     | auto-ets     |       15 |          1800 |          0.067 |       0.589 |        0.855 |   0.225 |
| news     | chronos-bolt |       15 |          1800 |          0.452 |       0.736 |        0.772 |   0.186 |
| news     | ensemble     |       15 |          1800 |          0.338 |       0.728 |        0.851 |   0.179 |
| news     | radiant      |       15 |          1098 |          0.332 |       0.733 |        0.781 |   0.178 |
| news     | radiant-core |       15 |          1098 |          0.012 |       0.637 |        0.605 |   0.242 |
| news     | seldon       |       15 |          1098 |          0.395 |       0.734 |        0.777 |   0.186 |
| news     | seldon-laws  |       15 |          1602 |          0.145 |       0.668 |        0.600 |   0.198 |
| news     | timesfm-2.5  |       15 |          1800 |          0.348 |       0.732 |        0.784 |   0.177 |
| politics | auto-ets     |       12 |           742 |         -0.012 |       0.606 |        0.843 |   0.230 |
| politics | chronos-bolt |       12 |           742 |          0.165 |       0.677 |        0.727 |   0.196 |
| politics | ensemble     |       12 |           742 |          0.096 |       0.637 |        0.801 |   0.205 |
| politics | radiant      |       12 |           742 |          0.156 |       0.601 |        0.723 |   0.220 |
| politics | radiant-core |       12 |           742 |          0.008 |       0.680 |        0.735 |   0.244 |
| politics | seldon       |       12 |           742 |          0.150 |       0.670 |        0.728 |   0.194 |
| politics | seldon-laws  |       12 |           742 |          0.096 |       0.797 |        0.659 |   0.200 |
| politics | timesfm-2.5  |       12 |           742 |          0.174 |       0.603 |        0.742 |   0.218 |
| tech     | auto-ets     |       30 |          3384 |         -0.000 |       0.615 |        0.876 |   0.231 |
| tech     | chronos-bolt |       30 |          3384 |          0.377 |       0.825 |        0.809 |   0.141 |
| tech     | ensemble     |       30 |          3384 |          0.319 |       0.814 |        0.897 |   0.144 |
| tech     | radiant      |       30 |          2040 |          0.434 |       0.836 |        0.799 |   0.113 |
| tech     | radiant-core |       30 |          2040 |          0.006 |       0.693 |        0.642 |   0.243 |
| tech     | seldon       |       30 |          2040 |          0.377 |       0.828 |        0.818 |   0.139 |
| tech     | seldon-laws  |       30 |          2936 |          0.252 |       0.859 |        0.766 |   0.120 |
| tech     | timesfm-2.5  |       30 |          3384 |          0.421 |       0.834 |        0.771 |   0.115 |
| weather  | auto-ets     |       34 |          1085 |          0.011 |       0.744 |        0.851 |   0.221 |
| weather  | chronos-bolt |       34 |          1085 |          0.169 |       0.801 |        0.785 |   0.214 |
| weather  | ensemble     |       34 |          1085 |          0.155 |       0.815 |        0.852 |   0.200 |
| weather  | radiant      |       34 |          1085 |          0.255 |       0.764 |        0.799 |   0.200 |
| weather  | radiant-core |       34 |          1085 |          0.000 |       0.687 |        0.847 |   0.242 |
| weather  | seldon       |       34 |          1085 |          0.169 |       0.801 |        0.790 |   0.214 |
| weather  | seldon-laws  |       34 |          1085 |          0.034 |       0.713 |        0.770 |   0.253 |
| weather  | timesfm-2.5  |       34 |          1085 |          0.258 |       0.763 |        0.797 |   0.200 |

## 5. How far ahead can it see?

Median skill versus the naive baseline by how many steps ahead the forecast is (days for news and tech attention, trading days for markets; yearly adoption series are too short for this and are left out). Where skill drops to zero is the limit of the model's foresight in that domain.

![Skill by step](plots/skill_by_step.png)

| domain   |   1 step |    2-5 |   6-10 |   11-20 |     21+ |
|:---------|---------:|-------:|-------:|--------:|--------:|
| markets  |   -0.010 | -0.003 |  0.015 |  -0.015 |  -0.012 |
| news     |    0.179 | -0.024 |  0.132 |   0.075 |   0.135 |
| politics |    0.154 |  0.208 |  0.120 |   0.174 |   0.082 |
| tech     |   -0.005 |  0.361 |  0.210 |   0.343 |   0.287 |
| weather  |    0.164 |  0.142 |  0.192 |   0.296 | nan     |

## 6. Are its odds honest?

Backtest forecasts grouped by the chance they gave of the series ending higher. `said` is the average probability given, `happened` is how often it really went up. When the two match, the odds can be taken at face value.

| domain   | odds given   |   forecasts |   said |   happened |
|:---------|:-------------|------------:|-------:|-----------:|
| markets  | 20%-40%      |          13 |  0.360 |      0.615 |
| markets  | 40%-60%      |         134 |  0.491 |      0.463 |
| markets  | 60%-80%      |          33 |  0.657 |      0.758 |
| news     | 0%-20%       |          11 |  0.129 |      0.364 |
| news     | 20%-40%      |          19 |  0.339 |      0.263 |
| news     | 40%-60%      |          20 |  0.487 |      0.450 |
| news     | 60%-80%      |          17 |  0.699 |      0.765 |
| news     | 80%-100%     |           5 |  0.838 |      0.800 |
| politics | 0%-20%       |          11 |  0.121 |      0.091 |
| politics | 20%-40%      |          21 |  0.325 |      0.381 |
| politics | 40%-60%      |          25 |  0.505 |      0.400 |
| politics | 60%-80%      |          21 |  0.698 |      0.762 |
| politics | 80%-100%     |           6 |  0.860 |      0.833 |
| tech     | 0%-20%       |          22 |  0.124 |      0.318 |
| tech     | 20%-40%      |          36 |  0.308 |      0.194 |
| tech     | 40%-60%      |          41 |  0.498 |      0.463 |
| tech     | 60%-80%      |          50 |  0.697 |      0.640 |
| tech     | 80%-100%     |          32 |  0.888 |      0.875 |
| weather  | 0%-20%       |          38 |  0.096 |      0.053 |
| weather  | 20%-40%      |          15 |  0.288 |      0.267 |
| weather  | 40%-60%      |          19 |  0.503 |      0.632 |
| weather  | 60%-80%      |          17 |  0.689 |      0.706 |
| weather  | 80%-100%     |          19 |  0.908 |      0.895 |

## 7. Every series

| series_id            | domain   | scale      | model       |      mae |   mase |   smape |   direction |   coverage80 |   pinball |   brier |   skill |   prob_skill |
|:---------------------|:---------|:-----------|:------------|---------:|-------:|--------:|------------:|-------------:|----------:|--------:|--------:|-------------:|
| aapl                 | markets  | individual | timesfm-2.5 |    8.705 |  3.692 |   0.030 |       0.500 |        0.849 |     1.449 |   0.250 |   0.025 |        0.022 |
| adoption_internet    | tech     | aggregate  | timesfm-2.5 |    2.341 |  0.774 |   0.032 |       1.000 |        1.000 |     0.260 |   0.002 |   0.460 |        0.526 |
| adoption_solar       | tech     | aggregate  | timesfm-2.5 |    0.254 | 64.139 |   0.421 |       0.750 |        0.417 |    27.337 |   0.197 |   0.441 |        0.282 |
| adoption_wind        | tech     | aggregate  | timesfm-2.5 |    0.165 | 31.187 |   0.249 |       0.833 |        0.694 |    12.482 |   0.124 |   0.646 |        0.416 |
| bitcoin              | markets  | individual | timesfm-2.5 | 5639.103 |  4.417 |   0.076 |       0.417 |        0.815 |     1.696 |   0.251 |  -0.016 |        0.015 |
| copper               | markets  | individual | timesfm-2.5 |    0.179 |  3.317 |   0.030 |       0.583 |        0.889 |     1.351 |   0.246 |   0.048 |       -0.009 |
| gold                 | markets  | individual | timesfm-2.5 |  167.546 |  7.290 |   0.037 |       0.333 |        0.821 |     2.911 |   0.258 |   0.017 |        0.087 |
| msci_world           | markets  | aggregate  | timesfm-2.5 |    2.643 |  2.707 |   0.014 |       0.750 |        0.798 |     1.049 |   0.179 |   0.012 |        0.024 |
| nasdaq100            | markets  | aggregate  | timesfm-2.5 |  765.631 |  4.237 |   0.028 |       0.667 |        0.750 |     1.708 |   0.207 |  -0.025 |        0.014 |
| news_climate         | news     | individual | timesfm-2.5 |    0.128 |  0.972 |   0.156 |       0.750 |        0.780 |     0.383 |   0.152 |   0.184 |        0.174 |
| news_composite       | news     | aggregate  | timesfm-2.5 |    0.117 |  1.447 |   0.139 |       0.750 |        0.786 |     0.577 |   0.174 |   0.121 |        0.118 |
| news_election        | news     | individual | timesfm-2.5 |    0.641 |  1.302 |   0.133 |       0.667 |        0.812 |     0.540 |   0.226 |   0.138 |        0.140 |
| news_inflation       | news     | individual | timesfm-2.5 |    0.308 |  1.009 |   0.156 |       0.500 |        0.783 |     0.390 |   0.324 |   0.182 |        0.199 |
| news_pandemic        | news     | individual | timesfm-2.5 |    0.234 |  1.270 |   0.116 |       0.583 |        0.741 |     0.520 |   0.250 |  -0.084 |       -0.062 |
| news_protest         | news     | individual | timesfm-2.5 |    0.475 |  1.612 |   0.200 |       0.667 |        0.765 |     0.654 |   0.174 |   0.066 |        0.076 |
| nvda                 | markets  | individual | timesfm-2.5 |    8.059 |  3.982 |   0.040 |       0.500 |        0.869 |     1.631 |   0.259 |   0.009 |       -0.006 |
| oil_wti              | markets  | individual | timesfm-2.5 |    6.286 |  4.409 |   0.075 |       0.500 |        0.806 |     1.690 |   0.227 |  -0.025 |        0.050 |
| politics_ceasefire   | politics | individual | timesfm-2.5 |    0.384 |  1.943 |   0.382 |       0.583 |        0.786 |     0.828 |   0.194 |   0.039 |        0.053 |
| politics_composite   | politics | aggregate  | timesfm-2.5 |    0.143 |  1.315 |   0.178 |       0.750 |        0.812 |     0.517 |   0.160 |   0.076 |        0.098 |
| politics_coup        | politics | individual | timesfm-2.5 |    0.085 |  0.819 |   0.218 |       0.417 |        0.777 |     0.330 |   0.296 |   0.131 |        0.179 |
| politics_impeachment | politics | individual | timesfm-2.5 |    0.073 |  0.924 |   0.261 |       0.750 |        0.839 |     0.389 |   0.166 |   0.114 |        0.149 |
| politics_referendum  | politics | individual | timesfm-2.5 |    0.119 |  1.531 |   0.296 |       0.583 |        0.783 |     0.626 |   0.202 |   0.087 |        0.118 |
| politics_sanctions   | politics | individual | timesfm-2.5 |    0.267 |  1.615 |   0.212 |       0.667 |        0.789 |     0.628 |   0.183 |   0.127 |        0.146 |
| politics_tariffs     | politics | individual | timesfm-2.5 |    0.302 |  1.309 |   0.211 |       0.750 |        0.780 |     0.546 |   0.212 |   0.317 |        0.284 |
| quakes_m45           | weather  | aggregate  | timesfm-2.5 |    7.724 |  0.953 |   0.313 |       0.750 |        0.750 |     0.386 |   0.142 |   0.178 |        0.181 |
| silver               | markets  | individual | timesfm-2.5 |    6.228 | 10.918 |   0.087 |       0.583 |        0.786 |     4.325 |   0.245 |   0.010 |        0.141 |
| sp500                | markets  | aggregate  | timesfm-2.5 |  107.505 |  2.841 |   0.015 |       0.583 |        0.798 |     1.129 |   0.223 |   0.036 |        0.035 |
| space_launches       | tech     | aggregate  | timesfm-2.5 |  218.395 |  8.692 |   0.333 |       0.250 |        0.556 |     3.938 |   0.353 |   0.026 |        0.045 |
| tech_composite       | tech     | aggregate  | timesfm-2.5 |    0.066 |  0.642 |   0.081 |       0.667 |        0.753 |     0.259 |   0.165 |   0.467 |        0.447 |
| tlt                  | markets  | individual | timesfm-2.5 |    0.921 |  1.387 |   0.011 |       0.417 |        0.885 |     0.553 |   0.266 |  -0.016 |        0.172 |
| tsla                 | markets  | individual | timesfm-2.5 |   23.710 |  3.161 |   0.062 |       0.750 |        0.865 |     1.257 |   0.246 |  -0.016 |       -0.039 |
| us10y                | markets  | aggregate  | timesfm-2.5 |    0.093 |  1.887 |   0.020 |       0.273 |        0.845 |     0.731 |   0.285 |  -0.106 |        0.051 |
| vix                  | markets  | aggregate  | timesfm-2.5 |    1.906 |  1.829 |   0.101 |       0.583 |        0.865 |     0.729 |   0.242 |  -0.072 |       -0.005 |
| weather_arctic_ice   | weather  | aggregate  | timesfm-2.5 |    0.106 |  1.521 |   0.016 |       1.000 |        0.863 |     0.601 |   0.006 |   0.793 |        0.764 |
| weather_london       | weather  | individual | timesfm-2.5 |    2.976 |  1.559 |   0.137 |       0.833 |        0.774 |     0.592 |   0.112 |   0.410 |        0.439 |
| weather_los_angeles  | weather  | individual | timesfm-2.5 |    2.750 |  1.580 |   0.091 |       0.583 |        0.762 |     0.624 |   0.180 |   0.053 |        0.045 |
| weather_new_delhi    | weather  | individual | timesfm-2.5 |    2.035 |  1.669 |   0.061 |       0.583 |        0.833 |     0.664 |   0.240 |   0.286 |        0.281 |
| weather_sydney       | weather  | individual | timesfm-2.5 |    2.338 |  1.019 |   0.111 |       0.750 |        0.804 |     0.392 |   0.159 |   0.022 |        0.106 |
| weather_tokyo        | weather  | individual | timesfm-2.5 |    3.372 |  1.492 |   0.127 |       0.833 |        0.637 |     0.573 |   0.143 |   0.052 |        0.060 |
| weather_world_air    | weather  | aggregate  | timesfm-2.5 |    0.082 |  2.042 |   0.005 |       0.917 |        0.869 |     0.774 |   0.087 |   0.581 |        0.573 |
| weather_world_sea    | weather  | aggregate  | timesfm-2.5 |    0.021 |  3.078 |   0.001 |       0.667 |        0.869 |     1.141 |   0.154 |   0.108 |        0.161 |
| wiki_ai              | tech     | individual | timesfm-2.5 | 1460.623 |  1.079 |   0.111 |       0.833 |        0.765 |     0.443 |   0.124 |   0.263 |        0.256 |
| wiki_battery         | tech     | individual | timesfm-2.5 |  153.006 |  1.060 |   0.200 |       0.917 |        0.798 |     0.418 |   0.163 |   0.413 |        0.479 |
| wiki_crispr          | tech     | individual | timesfm-2.5 |   89.381 |  0.594 |   0.116 |       0.583 |        0.732 |     0.238 |   0.221 |   0.324 |        0.348 |
| wiki_ev              | tech     | individual | timesfm-2.5 |   46.749 |  0.516 |   0.108 |       0.750 |        0.765 |     0.202 |   0.215 |   0.341 |        0.361 |
| wiki_fusion          | tech     | individual | timesfm-2.5 |   93.887 |  0.805 |   0.123 |       0.583 |        0.717 |     0.333 |   0.190 |   0.318 |        0.265 |
| wiki_gene_therapy    | tech     | individual | timesfm-2.5 |   27.974 |  0.491 |   0.153 |       0.667 |        0.723 |     0.197 |   0.149 |   0.371 |        0.386 |
| wiki_humanoid        | tech     | individual | timesfm-2.5 |   57.987 |  0.983 |   0.163 |       0.667 |        0.723 |     0.401 |   0.181 |   0.447 |        0.465 |
| wiki_llm             | tech     | individual | timesfm-2.5 |  307.917 |  0.567 |   0.091 |       0.833 |        0.756 |     0.232 |   0.142 |   0.513 |        0.502 |
| wiki_quantum         | tech     | individual | timesfm-2.5 |  365.001 |  0.928 |   0.135 |       0.583 |        0.750 |     0.403 |   0.241 |   0.501 |        0.486 |
| wiki_self_driving    | tech     | individual | timesfm-2.5 |   57.541 |  0.545 |   0.117 |       0.250 |        0.696 |     0.216 |   0.396 |   0.414 |        0.428 |
| wiki_starship        | tech     | individual | timesfm-2.5 |  880.775 |  0.933 |   0.281 |       0.667 |        0.738 |     0.409 |   0.247 |   0.152 |        0.130 |
| xom                  | markets  | individual | timesfm-2.5 |    5.497 |  4.403 |   0.038 |       0.333 |        0.806 |     1.794 |   0.288 |  -0.052 |       -0.043 |

## 8. What the model expects next

![What the model expects next](plots/outlook.png)

Latest forecasts recorded in the ledger (made with data up to each series' last date). Changes are relative to the last observed value; the range is the 10%-90% band; "chance higher" is the model's probability that the value on the target date is above today's (scored later with the Brier score: 0 is perfect, 0.25 is a coin flip).

### World events in the news

| series          |   last | target date   | median   | chance higher   | range (10%-90%)   |
|:----------------|-------:|:--------------|:---------|:----------------|:------------------|
| news_ai         |  2.731 | 2026-12-26    | -0.3%    | 49%             | -25.1% to +35.2%  |
| news_climate    |  0.76  | 2026-12-28    | +1.2%    | 52%             | -29.2% to +48.1%  |
| news_composite  |  0.884 | 2026-12-26    | -2.5%    | 40%             | -13.8% to +15.0%  |
| news_cyber      |  0.094 | 2026-12-26    | -57.1%   | 13%             | -82.3% to +11.4%  |
| news_drought    |  0.479 | 2026-12-29    | +3.6%    | 57%             | -19.4% to +36.8%  |
| news_earthquake |  1.593 | 2026-12-28    | -61.3%   | 5%              | -74.1% to -24.0%  |
| news_election   |  8.529 | 2026-12-28    | -44.4%   | 5%              | -57.2% to -16.4%  |
| news_energy     |  0.233 | 2026-12-29    | +11.6%   | 61%             | -33.1% to +95.0%  |
| news_floods     |  1.738 | 2026-12-26    | -21.1%   | 20%             | -40.1% to +16.2%  |
| news_heatwave   |  0.056 | 2026-12-28    | -26.3%   | 32%             | -74.9% to +105.1% |
| news_housing    |  0.209 | 2026-12-29    | -5.8%    | 43%             | -40.8% to +48.3%  |
| news_inflation  |  2.469 | 2026-12-28    | -24.8%   | 14%             | -46.5% to +4.4%   |
| news_jobs       |  0.783 | 2026-12-28    | -5.3%    | 38%             | -26.0% to +23.3%  |
| news_pandemic   |  2.147 | 2026-12-28    | -27.0%   | 5%              | -39.8% to -9.1%   |
| news_protest    |  1.572 | 2026-12-29    | +12.2%   | 72%             | -11.9% to +63.7%  |
| news_shortage   |  1.805 | 2026-12-28    | -9.3%    | 25%             | -24.5% to +9.5%   |
| news_space      |  0.293 | 2026-12-28    | -31.3%   | 20%             | -54.9% to +24.6%  |
| news_war        |  0.525 | 2026-12-26    | -23.4%   | 21%             | -46.5% to +19.7%  |
| news_wildfire   |  0.571 | 2026-12-28    | -6.0%    | 37%             | -26.4% to +27.4%  |

![news_ai](plots/news_ai.png)
![news_climate](plots/news_climate.png)
![news_composite](plots/news_composite.png)
![news_cyber](plots/news_cyber.png)
![news_drought](plots/news_drought.png)
![news_earthquake](plots/news_earthquake.png)
![news_election](plots/news_election.png)
![news_energy](plots/news_energy.png)
![news_floods](plots/news_floods.png)
![news_heatwave](plots/news_heatwave.png)
![news_housing](plots/news_housing.png)
![news_inflation](plots/news_inflation.png)
![news_jobs](plots/news_jobs.png)
![news_pandemic](plots/news_pandemic.png)
![news_protest](plots/news_protest.png)
![news_shortage](plots/news_shortage.png)
![news_space](plots/news_space.png)
![news_war](plots/news_war.png)
![news_wildfire](plots/news_wildfire.png)

### Political events

| series               |   last | target date   | median   | chance higher   | range (10%-90%)   |
|:---------------------|-------:|:--------------|:---------|:----------------|:------------------|
| politics_ceasefire   |  0.436 | 2026-12-28    | -6.0%    | 45%             | -50.3% to +96.3%  |
| politics_composite   |  1.083 | 2026-12-28    | -18.3%   | 24%             | -37.4% to +21.8%  |
| politics_corruption  |  2.819 | 2026-12-28    | -48.0%   | 5%              | -58.4% to -28.8%  |
| politics_coup        |  0.319 | 2026-12-29    | -0.2%    | 50%             | -27.2% to +66.4%  |
| politics_debt        |  0.157 | 2026-12-28    | -19.8%   | 31%             | -54.4% to +56.0%  |
| politics_hostage     |  0.123 | 2026-12-29    | +87.0%   | 95%             | +6.6% to +237.3%  |
| politics_immigration |  2.297 | 2026-12-28    | -39.6%   | 5%              | -56.3% to -7.0%   |
| politics_impeachment |  0.54  | 2026-12-28    | -58.5%   | 5%              | -73.4% to -22.3%  |
| politics_nato        |  0.724 | 2026-12-29    | +12.9%   | 62%             | -30.3% to +107.2% |
| politics_nuclear     |  0.224 | 2026-12-28    | -11.9%   | 40%             | -53.7% to +106.5% |
| politics_referendum  |  0.282 | 2026-12-29    | +4.4%    | 55%             | -28.9% to +90.7%  |
| politics_resign      |  1.142 | 2026-12-29    | -16.6%   | 29%             | -38.9% to +37.6%  |
| politics_sanctions   |  1.088 | 2026-12-28    | +0.8%    | 51%             | -26.8% to +48.5%  |
| politics_strikes     |  0.13  | 2026-12-28    | -30.7%   | 29%             | -70.3% to +64.7%  |
| politics_summits     |  0.098 | 2026-12-29    | -76.7%   | 19%             | -112.8% to +48.5% |
| politics_tariffs     |  0.916 | 2026-12-28    | -0.1%    | 50%             | -27.9% to +66.4%  |
| politics_un          |  1.142 | 2026-12-29    | -21.7%   | 22%             | -42.5% to +21.6%  |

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

| series     |      last | target date   | median   | chance higher   | range (10%-90%)   |
|:-----------|----------:|:--------------|:---------|:----------------|:------------------|
| aapl       |   354     | 2026-12-29    | +0.7%    | 56%             | -6.3% to +5.6%    |
| adbe       |   226.43  | 2026-12-29    | +0.4%    | 52%             | -14.8% to +16.3%  |
| amd        |   427.78  | 2026-12-29    | -3.2%    | 44%             | -25.8% to +29.8%  |
| amzn       |   258.74  | 2026-12-29    | -0.8%    | 45%             | -10.2% to +8.0%   |
| audusd     |     0.664 | 2026-12-30    | +0.0%    | 51%             | -2.9% to +3.4%    |
| avgo       |   324.3   | 2026-12-29    | -0.1%    | 50%             | -16.6% to +19.9%  |
| ba         |   171.02  | 2026-12-29    | +1.0%    | 53%             | -14.3% to +17.1%  |
| bitcoin    | 60285.6   | 2026-12-29    | -0.1%    | 50%             | -15.1% to +20.5%  |
| brk        |   574.12  | 2026-12-29    | -0.4%    | 47%             | -6.4% to +7.2%    |
| cattle     |   223.5   | 2026-12-29    | +1.0%    | 59%             | -4.6% to +6.4%    |
| cocoa      |  5074     | 2026-12-29    | -2.4%    | 44%             | -20.0% to +18.8%  |
| coffee     |   272.7   | 2026-12-29    | -0.4%    | 49%             | -13.0% to +16.2%  |
| copper     |     5.592 | 2026-12-30    | -1.9%    | 41%             | -13.9% to +9.9%   |
| corn       |   460     | 2026-12-30    | +0.9%    | 55%             | -8.2% to +13.1%   |
| cost       |  1079.73  | 2026-12-29    | -0.6%    | 45%             | -7.6% to +7.5%    |
| cotton     |    81.96  | 2026-12-29    | -0.9%    | 45%             | -9.9% to +9.5%    |
| crm        |   193.56  | 2026-12-29    | -0.5%    | 49%             | -17.4% to +19.6%  |
| dax        | 25373.7   | 2026-12-29    | +1.7%    | 67%             | -3.2% to +5.9%    |
| dis        |   128.59  | 2026-12-29    | -2.5%    | 34%             | -12.3% to +5.7%   |
| ethereum   |  1693.34  | 2026-12-29    | +3.5%    | 57%             | -19.8% to +41.1%  |
| eurusd     |     1.089 | 2026-12-30    | -0.2%    | 46%             | -2.7% to +2.7%    |
| ftse       | 10695.2   | 2026-12-29    | +1.1%    | 66%             | -2.3% to +4.1%    |
| gbpusd     |     1.305 | 2026-12-30    | -0.1%    | 48%             | -2.1% to +2.1%    |
| gold       |  3660.1   | 2026-12-30    | -0.0%    | 50%             | -8.1% to +10.4%   |
| googl      |   295.16  | 2026-12-29    | -3.8%    | 36%             | -16.5% to +9.8%   |
| hsi        | 22744.8   | 2026-12-30    | +0.1%    | 50%             | -7.8% to +8.7%    |
| intc       |    59.2   | 2026-12-29    | -1.3%    | 48%             | -29.5% to +50.0%  |
| jpm        |   322.31  | 2026-12-29    | +0.9%    | 57%             | -6.5% to +7.6%    |
| ko         |    95.94  | 2026-12-29    | -0.7%    | 44%             | -7.0% to +6.5%    |
| lly        |  1394.32  | 2026-12-29    | +0.1%    | 51%             | -10.7% to +11.7%  |
| mcd        |   278.42  | 2026-12-29    | +0.1%    | 51%             | -7.7% to +7.6%    |
| meta       |   633.47  | 2026-12-29    | +1.3%    | 55%             | -14.1% to +17.1%  |
| msci_world |   198.25  | 2026-12-29    | +2.6%    | 76%             | -2.6% to +6.6%    |
| msft       |   487.2   | 2026-12-29    | -1.0%    | 45%             | -11.4% to +8.7%   |
| nasdaq100  | 27065.4   | 2026-12-29    | +1.9%    | 61%             | -8.6% to +10.3%   |
| natgas     |     3.426 | 2026-12-30    | +1.9%    | 55%             | -16.2% to +29.6%  |
| nflx       |    61.58  | 2026-12-29    | -1.2%    | 46%             | -15.5% to +16.4%  |
| nikkei     | 60467.8   | 2026-12-30    | +1.0%    | 55%             | -9.5% to +12.1%   |
| nke        |    36.27  | 2026-12-29    | -2.2%    | 43%             | -16.3% to +13.3%  |
| nvda       |   152.55  | 2026-12-29    | +0.2%    | 50%             | -26.6% to +25.4%  |
| oil_brent  |    89.46  | 2026-12-30    | +0.2%    | 51%             | -14.6% to +17.4%  |
| oil_wti    |    83.91  | 2026-12-30    | -1.4%    | 45%             | -13.8% to +14.3%  |
| orcl       |   110.44  | 2026-12-29    | -3.1%    | 42%             | -22.3% to +20.1%  |
| palladium  |   887.5   | 2026-12-30    | +0.1%    | 50%             | -12.9% to +15.2%  |
| pfe        |    28.59  | 2026-12-29    | +0.1%    | 51%             | -7.0% to +7.7%    |
| platinum   |  1295.7   | 2026-12-30    | -1.2%    | 44%             | -11.9% to +11.9%  |
| silver     |    43.74  | 2026-12-30    | -0.5%    | 48%             | -13.4% to +16.0%  |
| solana     |    73.03  | 2026-12-29    | +3.3%    | 57%             | -18.4% to +33.8%  |
| soybeans   |  1264.5   | 2026-12-30    | +0.1%    | 51%             | -6.5% to +7.3%    |
| sp500      |  7344.73  | 2026-12-29    | +2.1%    | 70%             | -3.7% to +6.3%    |
| sugar      |    18.68  | 2026-12-29    | -0.9%    | 47%             | -12.7% to +15.0%  |
| tlt        |    81.51  | 2026-12-29    | +1.0%    | 67%             | -1.9% to +3.7%    |
| tsla       |   413.73  | 2026-12-29    | -1.6%    | 45%             | -17.3% to +14.9%  |
| unh        |   355.13  | 2026-12-29    | +4.2%    | 63%             | -11.0% to +21.8%  |
| us10y      |     4.923 | 2026-12-29    | -0.2%    | 48%             | -5.9% to +6.2%    |
| usdbrl     |     5.562 | 2026-12-30    | -1.0%    | 41%             | -6.5% to +6.7%    |
| usdcad     |     1.426 | 2026-12-30    | -0.2%    | 44%             | -1.9% to +1.8%    |
| usdchf     |     0.841 | 2026-12-30    | +0.2%    | 55%             | -2.5% to +2.7%    |
| usdinr     |    92.073 | 2026-12-30    | -0.4%    | 39%             | -2.5% to +1.7%    |
| usdjpy     |   159.879 | 2026-12-30    | +0.3%    | 60%             | -1.8% to +1.7%    |
| usdkrw     |  1324.78  | 2026-12-30    | +0.4%    | 59%             | -2.2% to +3.5%    |
| usdmxn     |    19.654 | 2026-12-30    | -0.1%    | 48%             | -4.4% to +5.0%    |
| visa       |   428.75  | 2026-12-29    | -0.4%    | 46%             | -7.4% to +5.9%    |
| vix        |    21.96  | 2026-12-29    | -14.1%   | 26%             | -32.5% to +20.0%  |
| wheat      |   597.75  | 2026-12-30    | +0.5%    | 53%             | -8.3% to +13.2%   |
| wmt        |   130.03  | 2026-12-29    | +0.2%    | 51%             | -8.9% to +8.2%    |
| xom        |   161.5   | 2026-12-29    | -0.0%    | 50%             | -9.8% to +11.1%   |
| xrp        |     0.95  | 2026-12-29    | -1.7%    | 45%             | -16.4% to +27.7%  |

![aapl](plots/aapl.png)
![adbe](plots/adbe.png)
![amd](plots/amd.png)
![amzn](plots/amzn.png)
![audusd](plots/audusd.png)
![avgo](plots/avgo.png)
![ba](plots/ba.png)
![bitcoin](plots/bitcoin.png)
![brk](plots/brk.png)
![cattle](plots/cattle.png)
![cocoa](plots/cocoa.png)
![coffee](plots/coffee.png)
![copper](plots/copper.png)
![corn](plots/corn.png)
![cost](plots/cost.png)
![cotton](plots/cotton.png)
![crm](plots/crm.png)
![dax](plots/dax.png)
![dis](plots/dis.png)
![ethereum](plots/ethereum.png)
![eurusd](plots/eurusd.png)
![ftse](plots/ftse.png)
![gbpusd](plots/gbpusd.png)
![gold](plots/gold.png)
![googl](plots/googl.png)
![hsi](plots/hsi.png)
![intc](plots/intc.png)
![jpm](plots/jpm.png)
![ko](plots/ko.png)
![lly](plots/lly.png)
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
![oil_brent](plots/oil_brent.png)
![oil_wti](plots/oil_wti.png)
![orcl](plots/orcl.png)
![palladium](plots/palladium.png)
![pfe](plots/pfe.png)
![platinum](plots/platinum.png)
![silver](plots/silver.png)
![solana](plots/solana.png)
![soybeans](plots/soybeans.png)
![sp500](plots/sp500.png)
![sugar](plots/sugar.png)
![tlt](plots/tlt.png)
![tsla](plots/tsla.png)
![unh](plots/unh.png)
![us10y](plots/us10y.png)
![usdbrl](plots/usdbrl.png)
![usdcad](plots/usdcad.png)
![usdchf](plots/usdchf.png)
![usdinr](plots/usdinr.png)
![usdjpy](plots/usdjpy.png)
![usdkrw](plots/usdkrw.png)
![usdmxn](plots/usdmxn.png)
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
| tech_composite           |     0.592 | 2026-12-27    | -15.9%   | 11%             | -27.2% to +0.6%   |
| wiki_6g                  |   417     | 2026-12-27    | +1.3%    | 53%             | -13.6% to +36.6%  |
| wiki_agi                 |  1368     | 2026-12-27    | -13.2%   | 26%             | -29.0% to +21.4%  |
| wiki_ai                  | 11476     | 2026-12-27    | -23.7%   | 5%              | -37.6% to -3.1%   |
| wiki_ar                  |   345     | 2026-12-27    | -21.7%   | 5%              | -37.5% to -1.6%   |
| wiki_battery             |   202     | 2026-12-27    | +3.8%    | 56%             | -23.3% to +65.5%  |
| wiki_carbon_capture      |   191     | 2026-12-27    | -51.8%   | 5%              | -71.0% to -28.3%  |
| wiki_crispr              |   510     | 2026-12-27    | -27.1%   | 5%              | -43.4% to -6.5%   |
| wiki_cultured_meat       |   276     | 2026-12-27    | -8.5%    | 34%             | -28.9% to +31.8%  |
| wiki_desalination        |   201     | 2026-12-27    | -6.4%    | 36%             | -30.8% to +36.1%  |
| wiki_drones              |   715     | 2026-12-27    | -3.2%    | 38%             | -20.0% to +20.9%  |
| wiki_ev                  |   282     | 2026-12-27    | -2.1%    | 41%             | -18.1% to +20.0%  |
| wiki_exoskeleton         |   117     | 2026-12-27    | -6.8%    | 30%             | -23.8% to +15.6%  |
| wiki_fusion              |   489     | 2026-12-27    | -3.3%    | 42%             | -24.3% to +30.3%  |
| wiki_gene_therapy        |   111     | 2026-12-27    | -18.7%   | 17%             | -37.6% to +8.4%   |
| wiki_heat_pump           |   415     | 2026-12-27    | +7.3%    | 62%             | -18.5% to +59.1%  |
| wiki_humanoid            |   256     | 2026-12-27    | -14.3%   | 23%             | -31.4% to +16.4%  |
| wiki_hydrogen            |    74     | 2026-12-27    | +37.8%   | 95%             | +1.7% to +93.1%   |
| wiki_llm                 |  2640     | 2026-12-27    | -19.3%   | 5%              | -31.7% to -4.3%   |
| wiki_microplastics       |   183     | 2026-12-27    | -5.4%    | 36%             | -26.6% to +27.4%  |
| wiki_mrna                |   134     | 2026-12-27    | +18.7%   | 78%             | -10.8% to +77.6%  |
| wiki_neuralink           |   947     | 2026-12-27    | -6.9%    | 38%             | -28.3% to +56.7%  |
| wiki_perovskite          |    74     | 2026-12-27    | +27.6%   | 77%             | -17.9% to +96.7%  |
| wiki_quantum             |  1514     | 2026-12-27    | -13.5%   | 24%             | -28.3% to +18.8%  |
| wiki_self_driving        |   316     | 2026-12-27    | -17.3%   | 17%             | -36.1% to +7.4%   |
| wiki_semaglutide         |  1032     | 2026-12-27    | -4.1%    | 36%             | -21.4% to +26.1%  |
| wiki_smr                 |   255     | 2026-12-27    | -7.7%    | 35%             | -34.2% to +29.6%  |
| wiki_solid_state_battery |   202     | 2026-12-27    | +3.8%    | 56%             | -23.3% to +65.5%  |
| wiki_space_tourism       |    98     | 2026-12-27    | -6.9%    | 35%             | -30.5% to +26.4%  |
| wiki_starship            |  1428     | 2026-12-27    | +0.2%    | 50%             | -21.9% to +84.0%  |
| wiki_synthetic_diamond   |   276     | 2026-12-27    | +2.0%    | 54%             | -18.8% to +37.2%  |
| wiki_vertical_farming    |    89     | 2026-12-27    | -1.7%    | 46%             | -26.0% to +30.4%  |
| wiki_vr                  |   416     | 2026-12-27    | -14.9%   | 14%             | -29.8% to +2.9%   |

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
![wiki_drones](plots/wiki_drones.png)
![wiki_ev](plots/wiki_ev.png)
![wiki_exoskeleton](plots/wiki_exoskeleton.png)
![wiki_fusion](plots/wiki_fusion.png)
![wiki_gene_therapy](plots/wiki_gene_therapy.png)
![wiki_heat_pump](plots/wiki_heat_pump.png)
![wiki_humanoid](plots/wiki_humanoid.png)
![wiki_hydrogen](plots/wiki_hydrogen.png)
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
![wiki_starship](plots/wiki_starship.png)
![wiki_synthetic_diamond](plots/wiki_synthetic_diamond.png)
![wiki_vertical_farming](plots/wiki_vertical_farming.png)
![wiki_vr](plots/wiki_vr.png)

### Weather and the planet

| series              |   last | target date   | median   | chance higher   | range (10%-90%)     |
|:--------------------|-------:|:--------------|:---------|:----------------|:--------------------|
| quakes_m45          | 36     | 2026-12-14    | -52.2%   | 5%              | -69.6% to -20.6%    |
| rain_berlin         |  0     | 2026-12-14    | +inf%    | 58%             | -inf% to +inf%      |
| rain_cape_town      |  0     | 2026-12-14    | +inf%    | 95%             | +inf% to +inf%      |
| rain_dubai          |  0     | 2026-12-14    | +inf%    | 55%             | -inf% to +inf%      |
| rain_lagos          |  4.5   | 2026-12-14    | -66.8%   | 18%             | -103.2% to +37.4%   |
| rain_london         |  2.8   | 2026-12-14    | -90.1%   | 24%             | -127.2% to +109.2%  |
| rain_los_angeles    |  3.7   | 2026-12-14    | -98.5%   | 11%             | -102.8% to +4.6%    |
| rain_mexico_city    |  0     | 2026-12-14    | +inf%    | 95%             | +inf% to +inf%      |
| rain_mumbai         |  0     | 2026-12-14    | -inf%    | 49%             | -inf% to +inf%      |
| rain_new_delhi      |  0     | 2026-12-14    | -inf%    | 47%             | -inf% to +inf%      |
| rain_new_york       |  9.8   | 2026-12-14    | -97.0%   | 5%              | -102.5% to -16.7%   |
| rain_paris          |  0     | 2026-12-14    | +inf%    | 54%             | -inf% to +inf%      |
| rain_sao_paulo      | 14.2   | 2026-12-14    | -60.1%   | 21%             | -109.4% to +54.6%   |
| rain_seoul          |  0.2   | 2026-12-14    | -55.4%   | 44%             | -101.8% to +1268.1% |
| rain_singapore      |  8.6   | 2026-12-14    | -21.2%   | 43%             | -108.1% to +173.1%  |
| rain_sydney         |  0.2   | 2026-12-14    | +189.9%  | 56%             | -515.1% to +3834.4% |
| rain_tokyo          |  0     | 2026-12-14    | +inf%    | 95%             | +inf% to +inf%      |
| rain_toronto        | 10.9   | 2026-12-14    | -99.0%   | 5%              | -101.7% to -57.9%   |
| weather_arctic_ice  |  9.678 | 2026-12-13    | +15.2%   | 95%             | +12.0% to +19.6%    |
| weather_berlin      |  1.5   | 2026-12-14    | +126.9%  | 70%             | -159.2% to +481.6%  |
| weather_cape_town   | 25.5   | 2026-12-14    | +0.2%    | 50%             | -15.8% to +25.3%    |
| weather_dubai       | 30.7   | 2026-12-14    | -12.5%   | 5%              | -19.5% to -3.7%     |
| weather_lagos       | 31.6   | 2026-12-14    | +0.9%    | 61%             | -3.2% to +4.5%      |
| weather_london      | 12.7   | 2026-12-14    | -32.5%   | 11%             | -61.4% to +1.7%     |
| weather_los_angeles | 21.9   | 2026-12-14    | -5.4%    | 37%             | -24.6% to +17.6%    |
| weather_mexico_city | 18.9   | 2026-12-14    | +12.7%   | 82%             | -5.6% to +27.1%     |
| weather_mumbai      | 33.5   | 2026-12-14    | +1.7%    | 62%             | -5.4% to +8.3%      |
| weather_new_delhi   | 23.3   | 2026-12-14    | -9.6%    | 11%             | -22.7% to +0.3%     |
| weather_new_york    | 15.4   | 2026-12-14    | -51.4%   | 5%              | -94.6% to -7.4%     |
| weather_paris       |  6.4   | 2026-12-14    | +22.2%   | 67%             | -39.9% to +95.3%    |
| weather_sao_paulo   | 26.3   | 2026-12-14    | +5.4%    | 64%             | -13.9% to +22.0%    |
| weather_seoul       | 14     | 2026-12-14    | -72.5%   | 5%              | -117.2% to -30.9%   |
| weather_singapore   | 30.6   | 2026-12-14    | +3.5%    | 76%             | -3.5% to +8.3%      |
| weather_sydney      | 22.4   | 2026-12-14    | +17.1%   | 82%             | -5.4% to +49.1%     |
| weather_tokyo       | 12.9   | 2026-12-14    | -9.4%    | 36%             | -42.5% to +24.9%    |
| weather_toronto     |  8.3   | 2026-12-14    | -61.0%   | 13%             | -123.6% to +7.6%    |
| weather_world_air   | 14.331 | 2026-12-09    | -3.5%    | 5%              | -5.9% to -1.9%      |
| weather_world_sea   | 21.003 | 2026-11-28    | -0.1%    | 36%             | -0.3% to +0.2%      |

![quakes_m45](plots/quakes_m45.png)
![rain_berlin](plots/rain_berlin.png)
![rain_cape_town](plots/rain_cape_town.png)
![rain_dubai](plots/rain_dubai.png)
![rain_lagos](plots/rain_lagos.png)
![rain_london](plots/rain_london.png)
![rain_los_angeles](plots/rain_los_angeles.png)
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
![weather_cape_town](plots/weather_cape_town.png)
![weather_dubai](plots/weather_dubai.png)
![weather_lagos](plots/weather_lagos.png)
![weather_london](plots/weather_london.png)
![weather_los_angeles](plots/weather_los_angeles.png)
![weather_mexico_city](plots/weather_mexico_city.png)
![weather_mumbai](plots/weather_mumbai.png)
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
| auto-ets | 10534 | 19 | -0.0% | 80% | 53% | 0.247 |
| chronos-bolt | 10534 | 19 | +10.9% | 68% | 67% | 0.196 |
| ensemble | 10534 | 19 | +6.6% | 78% | 64% | 0.201 |
| radiant | 6963 | 13 | +9.8% | 69% | 69% | 0.190 |
| radiant-core | 6963 | 13 | +0.2% | 67% | 65% | 0.239 |
| seldon | 6963 | 13 | +2.2% | 69% | 68% | 0.194 |
| seldon-laws | 9370 | 17 | +3.9% | 65% | 61% | 0.210 |
| timesfm-2.5 | 10534 | 19 | +11.5% | 67% | 67% | 0.199 |

**Is timesfm-2.5 really better than "no change"?** A Diebold-Mariano test on the weekly batches (Newey-West variance, as the batches' horizons overlap, with the Harvey-Leybourne-Newbold small-sample correction and Student's t):

- All areas: better than no change (p = 0.00)
- Stock and value markets: not distinguishable from no change (p = 0.40)
- World events in the news: better than no change (p = 0.03)
- Political events: not distinguishable from no change (p = 0.07)
- New technologies: better than no change (p = 0.00)
- Weather and the planet: better than no change (p = 0.04)

**Drift alarms** (forecasts due in the last 13 weeks): 272 raised. Every forecaster is tested on every series at once, so alarms must pass a Benjamini-Hochberg false-discovery cut of 5%.
- auto-ets on dax: range too wide
- auto-ets on eurusd: range too wide
- auto-ets on ftse: range too wide
- auto-ets on msft: range too wide
- auto-ets on news_composite: edge lost
- auto-ets on news_inflation: edge lost
- auto-ets on news_wildfire: range too wide
- auto-ets on politics_sanctions: range too wide
- auto-ets on rain_los_angeles: range too wide
- auto-ets on rain_new_delhi: range too wide
- auto-ets on rain_tokyo: range too wide
- auto-ets on weather_new_delhi: range too wide
- auto-ets on weather_new_delhi: edge lost
- auto-ets on weather_world_sea: edge lost
- auto-ets on wiki_6g: range too wide
- auto-ets on wiki_ar: range too wide
- auto-ets on wiki_cultured_meat: range too wide
- auto-ets on wiki_drones: range too wide
- auto-ets on wiki_mrna: range too wide
- auto-ets on wiki_neuralink: range too wide
- auto-ets on wiki_semaglutide: range too wide
- auto-ets on wiki_smr: range too wide
- chronos-bolt on dax: range too wide
- chronos-bolt on ethereum: range too wide
- chronos-bolt on ftse: range too wide
- chronos-bolt on msft: range too wide
- chronos-bolt on news_wildfire: range too wide
- chronos-bolt on rain_new_delhi: range too wide
- chronos-bolt on us10y: edge lost
- chronos-bolt on weather_arctic_ice: edge lost
- chronos-bolt on weather_london: edge lost
- chronos-bolt on weather_world_sea: edge lost
- chronos-bolt on wiki_6g: range too wide
- chronos-bolt on wiki_crispr: edge lost
- chronos-bolt on wiki_cultured_meat: range too wide
- chronos-bolt on wiki_drones: range too wide
- chronos-bolt on wiki_neuralink: range too wide
- chronos-bolt on wiki_semaglutide: range too wide
- chronos-bolt on wiki_smr: range too wide
- ensemble on dax: range too wide
- ensemble on ethereum: range too wide
- ensemble on eurusd: range too wide
- ensemble on ftse: range too wide
- ensemble on msft: range too wide
- ensemble on news_wildfire: range too wide
- ensemble on politics_sanctions: edge lost
- ensemble on rain_new_delhi: range too wide
- ensemble on rain_tokyo: range too wide
- ensemble on weather_london: edge lost
- ensemble on weather_new_delhi: range too wide
- ensemble on weather_world_sea: edge lost
- ensemble on wiki_6g: range too wide
- ensemble on wiki_ar: range too wide
- ensemble on wiki_battery: edge lost
- ensemble on wiki_cultured_meat: range too wide
- ensemble on wiki_drones: range too wide
- ensemble on wiki_humanoid: edge lost
- ensemble on wiki_mrna: range too wide
- ensemble on wiki_neuralink: range too wide
- ensemble on wiki_semaglutide: range too wide
- ensemble on wiki_smr: range too wide
- radiant on amzn: range too wide
- radiant on dax: range too wide
- radiant on ethereum: range too wide
- radiant on eurusd: range too wide
- radiant on ftse: range too wide
- radiant on msft: range too wide
- radiant on news_ai: range too wide
- radiant on news_wildfire: range too wide
- radiant on rain_new_delhi: range too wide
- radiant on weather_london: edge lost
- radiant on weather_world_sea: edge lost
- radiant on wiki_6g: range too wide
- radiant on wiki_crispr: edge lost
- radiant on wiki_cultured_meat: range too wide
- radiant on wiki_drones: range too wide
- radiant on wiki_neuralink: range too wide
- radiant on wiki_semaglutide: range too wide
- radiant-core on dax: range too wide
- radiant-core on eurusd: range too wide
- radiant-core on ftse: range too wide
- radiant-core on msft: range too wide
- radiant-core on news_ai: range too wide
- radiant-core on news_wildfire: range too wide
- radiant-core on politics_sanctions: edge lost
- radiant-core on rain_los_angeles: range too wide
- radiant-core on rain_new_delhi: range too wide
- radiant-core on rain_new_york: range too wide
- radiant-core on rain_sydney: range too wide
- radiant-core on rain_tokyo: range too wide
- radiant-core on weather_london: edge lost
- radiant-core on wiki_6g: range too wide
- radiant-core on wiki_cultured_meat: range too wide
- radiant-core on wiki_mrna: range too wide
- radiant-core on wiki_neuralink: range too wide
- seldon on dax: range too wide
- seldon on eurusd: range too wide
- seldon on ftse: range too wide
- seldon on msft: range too wide
- seldon on news_wildfire: range too wide
- seldon on rain_new_delhi: range too wide
- seldon on weather_arctic_ice: edge lost
- seldon on weather_london: edge lost
- seldon on weather_world_sea: edge lost
- seldon on wiki_6g: range too wide
- seldon on wiki_crispr: edge lost
- seldon on wiki_cultured_meat: range too wide
- seldon on wiki_drones: range too wide
- seldon on wiki_neuralink: range too wide
- seldon on wiki_semaglutide: range too wide
- seldon on wiki_smr: range too wide
- seldon-laws on dax: range too wide
- seldon-laws on ftse: range too wide
- seldon-laws on msft: range too wide
- seldon-laws on news_ai: range too wide
- seldon-laws on news_wildfire: range too wide
- seldon-laws on politics_sanctions: edge lost
- seldon-laws on rain_new_delhi: range too wide
- seldon-laws on rain_tokyo: range too wide
- seldon-laws on weather_arctic_ice: range too wide
- seldon-laws on weather_london: edge lost
- seldon-laws on weather_new_delhi: edge lost
- seldon-laws on wiki_6g: range too wide
- seldon-laws on wiki_cultured_meat: range too wide
- seldon-laws on wiki_drones: range too wide
- seldon-laws on wiki_mrna: range too wide
- seldon-laws on wiki_neuralink: range too wide
- seldon-laws on wiki_semaglutide: range too wide
- seldon-laws on wiki_smr: range too wide
- timesfm-2.5 on amzn: range too wide
- timesfm-2.5 on dax: range too wide
- timesfm-2.5 on eurusd: range too wide
- timesfm-2.5 on ftse: range too wide
- timesfm-2.5 on msft: range too wide
- timesfm-2.5 on news_ai: range too wide
- timesfm-2.5 on news_wildfire: range too wide
- timesfm-2.5 on rain_new_delhi: range too wide
- timesfm-2.5 on sp500: edge lost
- timesfm-2.5 on weather_london: edge lost
- timesfm-2.5 on weather_world_sea: edge lost
- timesfm-2.5 on wiki_6g: range too wide
- timesfm-2.5 on wiki_crispr: edge lost
- timesfm-2.5 on wiki_cultured_meat: range too wide
- timesfm-2.5 on wiki_drones: range too wide
- timesfm-2.5 on wiki_neuralink: range too wide
- timesfm-2.5 on wiki_semaglutide: range too wide
- auto-ets on aapl: range too wide
- auto-ets on ethereum: range too wide
- auto-ets on gold: range too narrow
- auto-ets on news_inflation: range too wide
- auto-ets on nvda: range too narrow
- auto-ets on politics_ceasefire: range too wide
- auto-ets on politics_coup: range too wide
- auto-ets on rain_new_york: range too wide
- auto-ets on silver: range too narrow
- auto-ets on sp500: range too narrow
- auto-ets on weather_new_york: range too wide
- auto-ets on weather_tokyo: range too wide
- auto-ets on wiki_crispr: range too wide
- auto-ets on wiki_fusion: range too wide
- auto-ets on wiki_gene_therapy: range too wide
- auto-ets on wiki_humanoid: range too wide
- auto-ets on wiki_llm: range too wide
- auto-ets on wiki_starship: range too wide
- chronos-bolt on aapl: range too wide
- chronos-bolt on bitcoin: range too narrow
- chronos-bolt on copper: range too narrow
- chronos-bolt on eurusd: range too wide
- chronos-bolt on news_climate: range too narrow
- chronos-bolt on news_election: range too narrow
- chronos-bolt on news_inflation: range too narrow
- chronos-bolt on news_pandemic: range too narrow
- chronos-bolt on news_war: range too narrow
- chronos-bolt on nvda: range too narrow
- chronos-bolt on politics_impeachment: range too narrow
- chronos-bolt on politics_referendum: range too narrow
- chronos-bolt on politics_sanctions: range too wide
- chronos-bolt on weather_arctic_ice: range too narrow
- chronos-bolt on weather_new_delhi: range too wide
- chronos-bolt on weather_sydney: range too wide
- chronos-bolt on wiki_ar: range too wide
- chronos-bolt on wiki_ev: range too narrow
- chronos-bolt on wiki_gene_therapy: range too wide
- chronos-bolt on wiki_llm: range too narrow
- chronos-bolt on wiki_self_driving: range too wide
- ensemble on copper: range too narrow
- ensemble on gold: range too narrow
- ensemble on news_climate: range too narrow
- ensemble on nvda: range too narrow
- ensemble on politics_ceasefire: range too wide
- ensemble on politics_coup: range too wide
- ensemble on politics_sanctions: range too wide
- ensemble on weather_sydney: range too wide
- ensemble on wiki_ai: range too wide
- ensemble on wiki_crispr: range too wide
- ensemble on wiki_fusion: range too wide
- ensemble on wiki_gene_therapy: range too wide
- ensemble on wiki_humanoid: range too wide
- ensemble on wiki_self_driving: range too wide
- ensemble on wiki_starship: range too wide
- radiant on natgas: range too wide
- radiant on news_war: range too narrow
- radiant on politics_referendum: range too narrow
- radiant on politics_sanctions: range too wide
- radiant on weather_los_angeles: range too wide
- radiant on weather_new_delhi: range too wide
- radiant on weather_sydney: range too wide
- radiant on wiki_humanoid: range too wide
- radiant on wiki_self_driving: range too wide
- radiant-core on ethereum: range too wide
- radiant-core on news_composite: range too narrow
- radiant-core on news_election: range too narrow
- radiant-core on news_inflation: range too narrow
- radiant-core on nvda: range too narrow
- radiant-core on politics_sanctions: range too wide
- radiant-core on tech_composite: range too narrow
- radiant-core on weather_arctic_ice: range too wide
- radiant-core on weather_new_york: range too wide
- radiant-core on wiki_ai: range too narrow
- radiant-core on wiki_llm: range too narrow
- radiant-core on wiki_self_driving: range too narrow
- seldon on ethereum: range too wide
- seldon on news_climate: range too narrow
- seldon on news_election: range too narrow
- seldon on news_war: range too narrow
- seldon on nvda: range too narrow
- seldon on politics_impeachment: range too narrow
- seldon on politics_referendum: range too narrow
- seldon on politics_sanctions: range too wide
- seldon on vix: range too narrow
- seldon on weather_new_delhi: range too wide
- seldon on weather_sydney: range too wide
- seldon on wiki_ar: range too wide
- seldon on wiki_humanoid: range too wide
- seldon on wiki_llm: range too narrow
- seldon on wiki_self_driving: range too wide
- seldon-laws on bitcoin: range too narrow
- seldon-laws on copper: range too narrow
- seldon-laws on gold: range too narrow
- seldon-laws on msci_world: range too narrow
- seldon-laws on nasdaq100: range too narrow
- seldon-laws on news_climate: range too narrow
- seldon-laws on news_composite: range too narrow
- seldon-laws on news_election: range too narrow
- seldon-laws on news_inflation: range too narrow
- seldon-laws on nvda: range too narrow
- seldon-laws on politics_sanctions: range too wide
- seldon-laws on silver: range too narrow
- seldon-laws on sp500: range too narrow
- seldon-laws on wiki_llm: range too narrow
- seldon-laws on wiki_self_driving: range too wide
- timesfm-2.5 on copper: range too narrow
- timesfm-2.5 on gold: range too narrow
- timesfm-2.5 on msci_world: range too narrow
- timesfm-2.5 on natgas: range too wide
- timesfm-2.5 on news_climate: range too narrow
- timesfm-2.5 on news_composite: range too narrow
- timesfm-2.5 on news_inflation: range too narrow
- timesfm-2.5 on news_pandemic: range too narrow
- timesfm-2.5 on news_war: range too narrow
- timesfm-2.5 on nvda: range too narrow
- timesfm-2.5 on politics_referendum: range too narrow
- timesfm-2.5 on politics_sanctions: range too wide
- timesfm-2.5 on silver: range too narrow
- timesfm-2.5 on sp500: range too narrow
- timesfm-2.5 on weather_new_delhi: range too wide
- timesfm-2.5 on weather_sydney: range too wide
- timesfm-2.5 on wiki_ai: range too wide
- timesfm-2.5 on wiki_crispr: range too narrow
- timesfm-2.5 on wiki_ev: range too narrow
- timesfm-2.5 on wiki_llm: range too narrow
- timesfm-2.5 on wiki_self_driving: range too wide

## 10. Volatility forecasts

Each market's volatility over the next week and month, forecast at every weekly origin from 2005-12-20 to 2026-11-24 and scored with QLIKE against the volatility that followed. Skill is against last month's volatility carried forward, on the same windows; p is a Diebold-Mariano test.

| Forecaster | Ahead | Windows | Skill | Beat it in | Typical miss | p |
|---|---|---|---|---|---|---|
| garch | 1 week | 67321 | +17.1% | 66 of 67 markets | 34% | 0.000 |
| ewma | 1 week | 67321 | +11.9% | 66 of 67 markets | 32% | 0.000 |
| timesfm-2.5 | 1 week | 168 | +10.3% | 7 of 14 markets | 23% | 0.170 |
| last-month | 1 week | 67321 | baseline |  | 32% |  |
| chronos-bolt | 1 week | 168 | -6.7% | 6 of 14 markets | 25% | 0.448 |
| seldon-laws | 1 week | 168 | -7.7% | 5 of 14 markets | 32% | 0.354 |
| radiant-core | 1 week | 168 | -40.4% | 3 of 14 markets | 39% | 0.717 |
| radiant | 1 week | 168 | -49.5% | 6 of 14 markets | 28% | 0.950 |
| seldon | 1 week | 168 | -105.5% | 4 of 14 markets | 35% | 0.371 |
| garch | 1 month | 67110 | +29.2% | 64 of 67 markets | 25% | 0.000 |
| ewma | 1 month | 67110 | +18.6% | 67 of 67 markets | 22% | 0.000 |
| last-month | 1 month | 67110 | baseline |  | 24% |  |
| seldon-laws | 1 month | 168 | -54.8% | 3 of 14 markets | 23% | 0.393 |
| timesfm-2.5 | 1 month | 168 | -62.0% | 7 of 14 markets | 25% | 0.109 |
| radiant-core | 1 month | 168 | -81.9% | 7 of 14 markets | 28% | 0.290 |
| chronos-bolt | 1 month | 168 | -88.6% | 9 of 14 markets | 19% | 0.022 |
| radiant | 1 month | 168 | -94.3% | 3 of 14 markets | 26% | 0.073 |
| seldon | 1 month | 168 | -197.3% | 4 of 14 markets | 32% | 0.032 |

Sealed volatility forecasts are in `predictions/vol_ledger.csv`, fingerprinted in `predictions/vol_seals.csv` and scored in `predictions/vol_scored.csv`.

## 11. Event odds

The chance that a news or technology series reaches, four weeks ahead, a level it reaches only one day in ten (a spike: above the 90th percentile of its last two years) or falls to a low it sees one day in ten (a lull). Odds are scored with the Brier score; skill is against climatology (10%) and against persistence (what followed days like the origin), on the same forecasts. p is a Diebold-Mariano test of the edge over climatology.

| Event | Forecaster | Forecasts | Happened | Said | Brier | vs climatology | vs persistence | p |
|---|---|---|---|---|---|---|---|---|
| lull | radiant | 300 | 19% | 21% | 0.1328 | +18.1% | +9.5% | 0.033 |
| lull | timesfm-2.5 | 300 | 19% | 20% | 0.1332 | +17.8% | +9.2% | 0.033 |
| lull | seldon-laws | 300 | 19% | 24% | 0.1373 | +15.3% | +6.5% | 0.099 |
| lull | seldon | 300 | 19% | 20% | 0.1429 | +11.8% | +2.6% | 0.131 |
| lull | chronos-bolt | 300 | 19% | 18% | 0.1450 | +10.6% | +1.2% | 0.119 |
| lull | persistence | 300 | 19% | 13% | 0.1468 | +9.4% | baseline | 0.155 |
| lull | radiant-core | 300 | 19% | 27% | 0.1525 | +5.9% | -3.9% | 0.586 |
| lull | climatology | 300 | 19% | 10% | 0.1621 | baseline | -10.4% |  |
| spike | timesfm-2.5 | 300 | 8% | 5% | 0.0664 | +13.3% | +6.7% | 0.016 |
| spike | chronos-bolt | 300 | 8% | 5% | 0.0674 | +12.1% | +5.4% | 0.032 |
| spike | radiant | 300 | 8% | 6% | 0.0676 | +11.8% | +5.1% | 0.043 |
| spike | seldon | 300 | 8% | 7% | 0.0700 | +8.7% | +1.8% | 0.339 |
| spike | persistence | 300 | 8% | 9% | 0.0712 | +7.1% | baseline | 0.012 |
| spike | climatology | 300 | 8% | 10% | 0.0766 | baseline | -7.6% |  |
| spike | seldon-laws | 300 | 8% | 11% | 0.0777 | -1.4% | -9.1% | 0.867 |
| spike | radiant-core | 300 | 8% | 11% | 0.0811 | -5.8% | -13.8% | 0.630 |

Sealed event odds are in `predictions/event_ledger.csv`, fingerprinted in `predictions/event_seals.csv` and scored in `predictions/event_scored.csv`.
