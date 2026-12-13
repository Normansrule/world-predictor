# Credits and attribution

World Predictor is a thin experimental layer on top of other people's open work. Everything it
uses is listed here with its licence or terms. If you reuse this project, please keep these
credits.

## Forecasting model

### TimesFM, Google Research
- Code: <https://github.com/google-research/timesfm> (Apache License 2.0)
- Python package: <https://pypi.org/project/timesfm/>
- Weights:
  - TimesFM 2.5 (default here): <https://huggingface.co/google/timesfm-2.5-200m-pytorch> (Apache License 2.0)
  - TimesFM 3.0 (optional): <https://huggingface.co/google/timesfm-3.0-pytorch>, licensed under
    `timesfm-non-commercial-license-v1.0`: non-commercial, non-production use only.
  - All releases: <https://huggingface.co/collections/google/timesfm-release-66e4be5fdb56e960c1e482a6>
- Paper: Abhimanyu Das, Weihao Kong, Rajat Sen, Yichen Zhou. *A decoder-only foundation model for
  time-series forecasting.* ICML 2024. <https://arxiv.org/abs/2310.10688>
- Blog posts: <https://research.google/blog/a-decoder-only-foundation-model-for-time-series-forecasting/>
  and <https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/>

TimesFM is "not an officially supported Google product" (from its README). This project is not
affiliated with or endorsed by Google.

```bibtex
@inproceedings{das2024decoder,
  title     = {A decoder-only foundation model for time-series forecasting},
  author    = {Das, Abhimanyu and Kong, Weihao and Sen, Rajat and Zhou, Yichen},
  booktitle = {Forty-first International Conference on Machine Learning},
  year      = {2024}
}
```

### Chronos, Amazon Science (optional rival model)
- Code: <https://github.com/amazon-science/chronos-forecasting> (Apache License 2.0)
- Weights: <https://huggingface.co/amazon/chronos-bolt-small> and <https://huggingface.co/amazon/chronos-2>;
  check each model card for its licence before commercial use.
- Paper: Abdul Fatir Ansari et al. *Chronos: Learning the Language of Time Series.* TMLR 2024.
  <https://arxiv.org/abs/2403.07815>

## Data sources

### World events: The GDELT Project
- DOC 2.0 API: <https://blog.gdeltproject.org/gdelt-doc-2-0-api-debuts/>
- Home: <https://www.gdeltproject.org/>
- Terms: GDELT data is free and open for unlimited use with attribution:
  "The GDELT Project, https://www.gdeltproject.org/". <https://www.gdeltproject.org/about.html#termsofuse>

### Markets: Yahoo Finance via yfinance
- yfinance by Ran Aroussi and contributors: <https://github.com/ranaroussi/yfinance> (Apache License 2.0)
- Price data comes from Yahoo Finance. yfinance is not affiliated with Yahoo, and the data is
  intended for personal and research use under Yahoo's terms:
  <https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html>. For that reason this repository
  does **not** commit raw price data; it is downloaded locally into `data/`.

### Technology attention: Wikimedia Pageviews API
- <https://wikitech.wikimedia.org/wiki/Analytics/AQS/Pageviews>
- Wikimedia Foundation; pageview data is released into the public domain (CC0).
  <https://wikitech.wikimedia.org/wiki/Analytics/Data_Lake/Traffic/Pageviews>

### Technology adoption: Our World in Data
- <https://ourworldindata.org/> charts used: `share-electricity-solar`, `share-electricity-wind`,
  `share-of-individuals-using-the-internet`.
- Licence: CC BY 4.0. Underlying sources (Ember, Energy Institute Statistical Review of World
  Energy, International Telecommunication Union, World Bank) are credited on each OWID chart page.

### Betting odds: Polymarket
- Public Gamma Markets API: <https://docs.polymarket.com/>, read
  without a key. Prices are shown with a link to each market and used under Polymarket's terms
  (<https://polymarket.com/tos>). This project is not affiliated with Polymarket, and nothing here is
  betting or financial advice.

## Software

- NumPy (BSD-3-Clause) <https://numpy.org/>
- pandas (BSD-3-Clause) <https://pandas.pydata.org/>
- Matplotlib (Matplotlib licence, BSD-compatible) <https://matplotlib.org/>
- Requests (Apache 2.0) <https://requests.readthedocs.io/>
- Plotly for Python (MIT), used only for the offline `results/dashboard.html` <https://github.com/plotly/plotly.py>.
  The web app in `site/` uses no chart library: its charts are hand-written SVG.
- statsforecast by Nixtla (Apache 2.0), optional, used for the AutoETS / AutoARIMA baselines
  <https://github.com/Nixtla/statsforecast>
- tabulate (MIT) <https://github.com/astanin/python-tabulate>
- PyTorch (BSD-3-Clause), installed with TimesFM <https://pytorch.org/>
- Hugging Face Hub client (Apache 2.0) <https://github.com/huggingface/huggingface_hub>

## Motion and the game

- **anime.js** by Julian Garnier (MIT) <https://github.com/juliangarnier/anime>, version 4.5.0, is shipped unchanged
  as `site/app/vendor/anime.umd.min.js` (its licence header is kept in the file). It animates Call It and the app's
  counters and entrances through the small wrapper in `site/app/js/motion.js`.
- **ZzFX** (Zuper Zmall Zound Zynth) by Frank Force (MIT) <https://github.com/KilledByAPixel/ZzFX>, version 1.4.0
  (the Micro edition), is shipped as `site/app/vendor/zzfx.js` with its full licence text. One change: the audio
  context is made on the first sound rather than when the file loads. It makes Call It's sound effects.
- **Pip**, the Call It bunny mascot, was drawn for this project from plain SVG shapes and is covered by this repository's
  own licence.
- **GSAP skills** by GreenSock (MIT) <https://github.com/greensock/gsap-skills>: the motion rules the wrapper follows
  (transform and opacity only, short entrances, reduced motion respected). No GSAP code is used.
- **bklit UI** (MIT) <https://github.com/bklit/bklit-ui>: the idea of gradient areas under chart lines and a dot that
  follows the hover. Re-drawn in the app's own SVG chart kit; no code copied.
- **build-your-own-x** (CodeCrafters) <https://github.com/codecrafters-io/build-your-own-x>: its list of game-loop
  tutorials informed Call It's round, reveal and score loop. Ideas only.
- **OpenManus** (MIT) <https://github.com/FoundationAgents/OpenManus> was reviewed for this round; an agent framework,
  it has no part in the app.

## Trading references

The fast lane (lead-lag scan, fear clock, risk-first move sizing) learned its methods from three open-source
trading projects. Ideas only, no code copied: AutoHedge by The Swarm Corporation (MIT)
<https://github.com/The-Swarm-Corporation/AutoHedge>, Vibe-Trading by HKUDS (MIT)
<https://github.com/HKUDS/Vibe-Trading> and FinceptTerminal by Fincept Corporation (AGPL-3.0)
<https://github.com/Fincept-Corporation/FinceptTerminal>. Details are in [REFERENCES.md](REFERENCES.md).

## Further references

Twenty open-source repositories and the modelling theories this project draws on are listed in
[REFERENCES.md](REFERENCES.md).

## Inspiration

- **Design.** The look and motion were inspired by, and contain no code from: Apple's product pages
  (exploded-view scrolling), Bartosz Ciechanowski's explorable explanations, Teenage Engineering,
  Nothing, Framework, Stripe, Linear, Vercel, The Pudding, Reuters Graphics, Our World in Data,
  Distill, Observable Plot, Metaculus, Polymarket, earth.nullschool.net, Windy, Codrops, Bramus Van
  Damme's scroll-driven animation demos, Josh W. Comeau, MDN, GSAP ScrollTrigger and Scrollama
  (patterns only), and the READMEs of Supabase, Excalidraw, tldraw, uv, Rich and VHS via
  awesome-readme. All fifty are listed with links in [docs/DESIGN.md](docs/DESIGN.md).
- **Design.** The "Sealed Ledger" terminal redesign (October 2026) used three design-engineering guides
  as checklists, with no code taken from them: [Impeccable](https://github.com/pbakaus/impeccable) by
  Paul Bakaus (Apache-2.0), [taste-skill](https://github.com/Leonxlnx/taste-skill) (MIT) and
  [Emil Kowalski's skills](https://github.com/emilkowalski/skills) (MIT). The concept, colours, type and
  how it was audited are in [docs/DESIGN.md](docs/DESIGN.md).
- **Fonts.** The app uses each device's own system font (San Francisco on Apple devices) and IBM Plex Mono for
  terminal readouts; the landing page and README art also use Newsreader and IBM Plex Sans. All three are under
  the SIL Open Font Licence, served by Google Fonts.
- **Calmer design and the command bar (December 2026).** Ideas only, no code: Apple's Human Interface
  Guidelines, read through the Apple-Hig-Designer guide (MIT) and the apple-design-skill mirror (Apache-2.0;
  the guidelines themselves belong to Apple Inc.), for the large title, a few small cards first and the rest
  one tap away; and [FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal) by Fincept
  Corporation (AGPL-3.0), for the terminal-style command bar that answers a ticker code at once. No Fincept
  code was copied, so its AGPL licence does not apply here.

- **World Monitor** by koala73 (AGPL-3.0) <https://github.com/koala73/worldmonitor>, and Alek's fork
  **Terra Atlas** <https://github.com/Normansrule/worldmonitor>. World Predictor borrows their product
  idea: a GitHub Pages web app plus a full downloadable version, built from the same static site and
  released from tags. No code was copied, so World Monitor's AGPL licence does not apply here.

- Isaac Asimov, *Foundation* (1951) and the Foundation series, which introduced Hari Seldon and
  psychohistory. Only the idea is referenced; no text from the books is reproduced. The challenger
  model, Seldon, is named after him: this project's own forecaster, built on forecast combination
  (Bates & Granger, 1969), the damped trend (Gardner & McKenzie, 1985) and mean reversion
  (Uhlenbeck & Ornstein, 1930), and checked on the M4 competition's public daily series
  (Makridakis et al., 2020; data from <https://github.com/Mcompetitions/M4-methods>, not redistributed here).

### Vibe-Trading, HKUDS
- <https://github.com/HKUDS/Vibe-Trading> (MIT License). One idea, no code copied: test a trading rule
  with costs and choose its settings on training windows only, then judge it on the rest
  (`follow.py`, the Markets desk's "Would following the forecasts have made money?").
- Also reviewed in the same batch and not used: AutoHedge (MIT; places live trades), FinceptTerminal
  and Securo (AGPL-3.0, so nothing was taken), God's Eye View, Open Eagle Eye and OpenTrafficCamMap
  (live cameras and aircraft, not forecastable series), changedetection.io, Firecrawl, SearXNG,
  LibreTranslate, LibreChat and the skill and agent collections (superpowers and others).

### Hallmark, Together AI
- <https://www.usehallmark.com> (MIT License). Its "never ship" floor (contrast, focus, reduced motion,
  phone layout) is the checklist for the round 6 accessibility measurement, with taste-skill and the Apple
  design skills from the same batch. No code copied.

### TradingAgents, Tauric Research
- <https://github.com/TauricResearch/TradingAgents> (Apache License 2.0). Xiao, Y., Sun, E., Luo, D., &
  Wang, W. (2024). *TradingAgents: Multi-agents LLM financial trading framework*. arXiv:2412.20138.
- Two ideas, no code copied: reading Polymarket's open, forward-looking markets ranked by volume
  (`bets.py`), and its five-tier Buy-to-Sell rating, which was tested on the backtest and not shipped
  (see the README's fourth lab round).
- Also reviewed for this round and not used: Argus (AGPL-3.0, so nothing was taken), the Playwright MCP
  server (the app's checks use Playwright directly), ElevenLabs MCP, free-sfx, a SpaceX ISS docking
  simulator, Anthropic's skills, awesome-claude-skills and claude-code-maestro.

## Methods

Cited in APA style (7th edition); the full bibliography is in [REFERENCES.md](REFERENCES.md#bibliography-apa-7th-edition).

- Mean absolute scaled error (MASE): Hyndman, R. J., & Koehler, A. B. (2006). Another look at measures of forecast accuracy. *International Journal of Forecasting, 22*(4), 679–688. https://doi.org/10.1016/j.ijforecast.2006.03.001
- Pinball (quantile) loss: Koenker, R., & Bassett, G., Jr. (1978). Regression quantiles. *Econometrica, 46*(1), 33–50. https://doi.org/10.2307/1913643
- Proper scoring and interval coverage: Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association, 102*(477), 359–378. https://doi.org/10.1198/016214506000001437
- Prediction markets as forecasts: Wolfers, J., & Zitzewitz, E. (2004). Prediction markets. *Journal of Economic Perspectives, 18*(2), 107–126. https://doi.org/10.1257/0895330041371321
- Brier score for the odds: Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review, 78*(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2
- Rolling-origin backtests: Tashman, L. J. (2000). Out-of-sample tests of forecasting accuracy: An analysis and review. *International Journal of Forecasting, 16*(4), 437–450. https://doi.org/10.1016/S0169-2070(00)00065-0
