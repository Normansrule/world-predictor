// The arcade side of Call It: Pip (the game's own mascot, drawn here in SVG), what Pip says, short
// history cards for the stretch just revealed, and the honest yardsticks for a run (coin flippers and
// your own past runs). Kept apart from play.js so it can be tested on its own.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // ---------- Pip ----------
  // A small rounded tile with big eyes and an antenna that ends in a tiny up-arrow. Moods: idle, happy,
  // wow, sad, think. Drawn from plain shapes; it is this app's own character.
  function pip(mood = "idle", size = 96) {
    const eyes = {
      happy: `<path d="M38 60 Q46 50 54 60" class="pp-lid"/><path d="M66 60 Q74 50 82 60" class="pp-lid"/>`,
      sad: `<circle cx="46" cy="62" r="9" class="pp-eye"/><circle cx="74" cy="62" r="9" class="pp-eye"/><circle cx="46" cy="66" r="4.5" class="pp-pupil"/><circle cx="74" cy="66" r="4.5" class="pp-pupil"/>
        <path d="M38 53 L53 48" class="pp-brow"/><path d="M82 53 L67 48" class="pp-brow"/>`,
      wow: `<circle cx="46" cy="60" r="11" class="pp-eye"/><circle cx="74" cy="60" r="11" class="pp-eye"/><circle cx="46" cy="60" r="6" class="pp-pupil"/><circle cx="74" cy="60" r="6" class="pp-pupil"/>
        <circle cx="48.5" cy="57" r="2.4" class="pp-glint"/><circle cx="76.5" cy="57" r="2.4" class="pp-glint"/>`,
      think: `<circle cx="46" cy="62" r="9" class="pp-eye"/><circle cx="74" cy="62" r="9" class="pp-eye"/><circle cx="49" cy="58" r="4.5" class="pp-pupil"/><circle cx="77" cy="58" r="4.5" class="pp-pupil"/>`,
      idle: `<g class="pp-blink"><circle cx="46" cy="62" r="9" class="pp-eye"/><circle cx="74" cy="62" r="9" class="pp-eye"/><circle cx="47" cy="63" r="4.8" class="pp-pupil"/><circle cx="75" cy="63" r="4.8" class="pp-pupil"/>
        <circle cx="49" cy="60.5" r="1.8" class="pp-glint"/><circle cx="77" cy="60.5" r="1.8" class="pp-glint"/></g>`,
    };
    const mouth = {
      happy: `<path d="M50 76 Q60 90 70 76 Z" class="pp-open"/>`,
      wow: `<ellipse cx="60" cy="82" rx="5" ry="6" class="pp-open"/>`,
      sad: `<path d="M51 85 Q60 78 69 85" class="pp-mouth"/>`,
      think: `<path d="M53 81 L67 79" class="pp-mouth"/>`,
      idle: `<path d="M52 78 Q60 86 68 78" class="pp-mouth"/>`,
    };
    const extra = mood === "happy" || mood === "wow"
      ? `<path d="M14 30 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z" class="pp-star"/><path d="M100 22 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z" class="pp-star"/>`
      : mood === "sad" ? `<path d="M93 46 q5 8 0 11 q-5 -3 0 -11z" class="pp-drop"/>` : mood === "think" ? `<circle cx="100" cy="34" r="3" class="pp-dot"/><circle cx="107" cy="24" r="4.5" class="pp-dot"/>` : "";
    return `<svg class="pip pip-${mood}" viewBox="0 0 120 120" width="${size}" height="${size}" role="img" aria-label="Pip, the Call It mascot, looking ${mood === "idle" ? "ready" : mood}">
      <defs><linearGradient id="pp-body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a89bff"/><stop offset="1" stop-color="#6f5ee8"/></linearGradient></defs>
      <ellipse cx="60" cy="112" rx="30" ry="5" class="pp-shadow"/>
      <g class="pp-bob">
        <path d="M60 32 L60 14" class="pp-stalk"/><path d="M52 20 L60 10 L68 20" class="pp-arrow"/>
        <rect x="18" y="30" width="84" height="76" rx="30" fill="url(#pp-body)"/>
        <ellipse cx="60" cy="94" rx="24" ry="9" class="pp-belly"/>
        <ellipse cx="34" cy="76" rx="6" ry="3.5" class="pp-cheek"/><ellipse cx="86" cy="76" rx="6" ry="3.5" class="pp-cheek"/>
        ${eyes[mood] || eyes.idle}${mouth[mood] || mouth.idle}
        <ellipse cx="44" cy="106" rx="9" ry="4" class="pp-foot"/><ellipse cx="76" cy="106" rx="9" ry="4" class="pp-foot"/>
      </g>${extra}</svg>`;
  }

  // What Pip says. Encouraging, never pushy: no "don't lose your streak", no countdowns to come back.
  const LINES = {
    hello: ["Hi, I'm Pip! Every chart here really happened. Let's see what you can read in it.", "Real charts, hidden endings. Shall we?", "No future-guessing here: just the past, revealed the moment you call it."],
    right: ["Nice read!", "You saw that coming.", "Called it!", "Sharp eyes.", "That's the one."],
    combo: ["Combo! You're on a roll.", "Streak ×{c}! Keep that rhythm.", "Hot hand! ×{c}."],
    crowd: ["You beat the machines on that one!", "Most of the models missed it. You didn't.", "Against the crowd, and right!"],
    lone: ["All three machines were wrong. You weren't!", "Lone wolf! Nobody else saw that."],
    wrong: ["Charts are slippery. Next one!", "Even the models miss plenty.", "That one fooled me too.", "Shake it off."],
    timeout: ["Out of time, no harm done.", "Too slow, but there's always the next chart."],
    bull: ["Bullseye!", "Right on the number!"],
    end_good: ["What a run!", "You read those charts like a pro.", "The machines will want a rematch."],
    end_ok: ["Solid run. Every chart teaches something.", "Not bad at all!"],
    end_low: ["Tough deal. Charts can be cruel.", "The past is harder to read than it looks, isn't it?"],
  };
  function say(kind, combo = 1, rand = Math.random) {
    const list = LINES[kind] || LINES.right;
    return list[Math.floor(rand() * list.length)].replace("{c}", String(combo));
  }

  // ---------- history cards ----------
  // Well-documented events, matched to a revealed stretch by date and topic. d: the day; a: areas it
  // touches ("*" for any); m: a pattern of series ids it is most about; t: one plain sentence.
  const HISTORY = [
    { d: "2016-11-08", a: ["markets", "news", "politics"], t: "Donald Trump wins the US presidential election; US stocks rally in the weeks after." },
    { d: "2017-12-17", a: ["markets"], m: "bitcoin|crypto|eth", t: "Bitcoin peaks near $20,000 at the height of the 2017 crypto boom, then loses most of its value over 2018." },
    { d: "2018-02-05", a: ["markets"], m: "vix|sp500|dow|nasdaq", t: "\"Volmageddon\": the VIX fear gauge more than doubles in a day and the Dow drops 1,175 points." },
    { d: "2018-03-22", a: ["markets", "politics", "news"], t: "The US announces tariffs on Chinese goods; the US-China trade war begins." },
    { d: "2018-12-24", a: ["markets"], t: "A Christmas Eve sell-off caps the worst December for US stocks since 1931; they rebound sharply after." },
    { d: "2019-05-05", a: ["markets", "politics"], t: "The US says it will raise tariffs on $200 billion of Chinese goods; markets slide." },
    { d: "2019-07-25", a: ["weather"], m: "paris|europe", t: "Paris records 42.6 °C, its hottest day on record, in a European heatwave." },
    { d: "2019-08-14", a: ["markets"], m: "treasury|yield|rates|gold", t: "The US yield curve inverts (2-year above 10-year), a classic recession warning." },
    { d: "2020-01-03", a: ["news", "politics", "markets"], m: "oil|brent|wti|gold", t: "A US strike kills Iranian general Qasem Soleimani; oil and gold jump." },
    { d: "2020-02-24", a: ["*"], t: "COVID-19 spreads beyond China; stocks begin their fastest crash in history." },
    { d: "2020-03-11", a: ["*"], t: "The WHO declares COVID-19 a pandemic." },
    { d: "2020-03-23", a: ["markets"], t: "Stocks bottom after the S&P 500 lost about a third of its value in a month; the Fed pledges unlimited support." },
    { d: "2020-04-20", a: ["markets"], m: "oil|wti|brent", t: "US oil futures settle below zero (−$37.63 a barrel) as storage runs out." },
    { d: "2020-08-04", a: ["markets"], m: "gold|silver", t: "Gold rises above $2,000 an ounce for the first time." },
    { d: "2020-11-09", a: ["markets", "news"], t: "Pfizer and BioNTech report a vaccine about 90% effective; markets surge." },
    { d: "2021-01-06", a: ["news", "politics"], t: "Rioters storm the US Capitol." },
    { d: "2021-01-27", a: ["markets"], m: "gme|sp500|vix", t: "The GameStop short squeeze, driven by small investors, peaks." },
    { d: "2021-03-11", a: ["tech", "markets"], m: "nft|crypto|eth|bitcoin", t: "A Beeple NFT sells for $69 million at Christie's, the height of the NFT craze." },
    { d: "2021-06-29", a: ["weather"], t: "Lytton, Canada hits 49.6 °C in the Pacific Northwest heat dome, a Canadian record." },
    { d: "2021-10-28", a: ["tech", "markets"], m: "meta|metaverse", t: "Facebook renames itself Meta and bets on the metaverse." },
    { d: "2021-11-10", a: ["markets"], m: "bitcoin|crypto|eth", t: "Bitcoin reaches an all-time high near $69,000." },
    { d: "2022-02-24", a: ["*"], t: "Russia invades Ukraine; oil, gas and wheat prices jump." },
    { d: "2022-03-16", a: ["markets"], t: "The Fed raises rates for the first time since 2018, starting its fastest hiking cycle in decades." },
    { d: "2022-06-13", a: ["markets"], t: "The S&P 500 closes in a bear market, more than 20% below its January peak." },
    { d: "2022-07-19", a: ["weather"], m: "london|uk", t: "The UK records 40 °C for the first time (40.3 °C at Coningsby)." },
    { d: "2022-09-08", a: ["news", "politics"], t: "Queen Elizabeth II dies after 70 years on the throne." },
    { d: "2022-11-11", a: ["markets", "tech"], m: "bitcoin|crypto|eth", t: "Crypto exchange FTX files for bankruptcy; crypto prices tumble." },
    { d: "2022-11-30", a: ["tech"], t: "OpenAI releases ChatGPT; it reaches 100 million users in about two months." },
    { d: "2023-03-10", a: ["markets", "news"], t: "Silicon Valley Bank fails, the largest US bank failure since 2008." },
    { d: "2023-03-14", a: ["tech"], m: "ai|llm|gpt", t: "GPT-4 is released." },
    { d: "2023-05-25", a: ["markets", "tech"], m: "nvda|nasdaq|ai|semi", t: "Nvidia jumps about 24% in a day on soaring AI chip demand." },
    { d: "2023-08-08", a: ["weather"], t: "Copernicus confirms July 2023 as the hottest month on record worldwide." },
    { d: "2023-10-07", a: ["news", "politics"], m: "oil|gold|war|israel", t: "Hamas attacks Israel; war in Gaza follows." },
    { d: "2024-01-10", a: ["markets"], m: "bitcoin|crypto", t: "US regulators approve the first spot bitcoin ETFs." },
    { d: "2024-07-13", a: ["news", "politics"], t: "An assassination attempt on Donald Trump at a rally in Butler, Pennsylvania." },
    { d: "2024-08-05", a: ["markets"], t: "A global rout as the yen carry trade unwinds: Japan's Nikkei falls 12% in a day and the VIX spikes." },
    { d: "2024-09-18", a: ["markets"], t: "The Fed cuts rates by half a point, its first cut since 2020." },
    { d: "2024-11-05", a: ["markets", "news", "politics"], t: "Donald Trump wins the US election; bitcoin and US stocks rally." },
    { d: "2025-01-27", a: ["markets", "tech"], m: "nvda|nasdaq|ai|semi|tsm", t: "The DeepSeek shock: Nvidia loses about $590 billion of market value in one day." },
    { d: "2025-03-14", a: ["markets"], m: "gold", t: "Gold passes $3,000 an ounce for the first time." },
    { d: "2025-04-03", a: ["*"], t: "Sweeping US \"Liberation Day\" tariffs: the S&P 500 falls about 10% in two days." },
    { d: "2025-04-09", a: ["markets"], t: "A 90-day tariff pause: the S&P 500 jumps about 9.5% in one day, one of its best days ever." },
    { d: "2025-04-21", a: ["news"], t: "Pope Francis dies; Pope Leo XIV is elected on 8 May." },
    { d: "2025-10-08", a: ["markets"], m: "gold", t: "Gold passes $4,000 an ounce for the first time." },
  ];
  const ms = (d) => Date.parse(String(d).slice(0, 10) + "T00:00:00Z");
  // The events nearest a revealed stretch: a week or so either side, best topic match first.
  function history(R, max = 2) {
    if (!R || !R.from || !R.to) return [];
    const lo = ms(R.from) - 21 * 864e5, hi = ms(R.to) + 7 * 864e5;
    const scored = [];
    for (const e of HISTORY) {
      const t = ms(e.d);
      if (t < lo || t > hi) continue;
      const idHit = e.m && new RegExp(e.m).test(R.id || "");
      const areaHit = e.a.includes(R.domain);
      if (!idHit && !areaHit && !e.a.includes("*")) continue;
      scored.push([(idHit ? 3 : 0) + (areaHit ? 2 : 0) + (e.a.includes("*") ? 1 : 0) - Math.abs(t - ms(R.to)) / (60 * 864e5), e]);
    }
    return scored.sort((a, b) => b[0] - a[0]).slice(0, max).map((x) => x[1]);
  }
  // When nothing famous happened: what the stretch itself says, from its own numbers.
  function stretchFact(R) {
    const H = R.ans.length; if (!H || !R.typical) return "";
    const move = Math.abs(R.end - R.last), k = move / R.typical;
    let big = 0, at = null;
    const seq = [[R.from, R.last], ...R.ans];
    for (let i = 1; i < seq.length; i++) { const j = Math.abs(seq[i][1] - seq[i - 1][1]); if (j > big) { big = j; at = seq[i][0]; } }
    const size = k >= 2 ? "a big move, about " + k.toFixed(1) + "× its typical move over that length" : k >= 0.8 ? "a normal-sized move for it" : "a small move, smaller than usual for it";
    return `This was ${size}.${at ? ` Its biggest single step came on ${at}.` : ""}`;
  }
  function card(R, day = (d) => d) {
    const ev = history(R);
    const items = ev.map((e) => `<li><time>${esc(day(e.d))}</time>${esc(e.t)}</li>`).join("");
    return `<aside class="pl-hist"><h4>${ev.length ? "Meanwhile in history" : "About this stretch"}</h4>${items ? `<ul>${items}</ul>` : ""}<p>${esc(stretchFact(R))}</p></aside>`;
  }

  // ---------- honest yardsticks ----------
  // Share of pure coin flippers you beat with k right of n (ties count half): exact binomial.
  function coinBeat(k, n) {
    if (!n) return 0.5;
    let below = 0, at = 0, c = 1;  // c = C(n, i)
    for (let i = 0; i <= n; i++) {
      if (i > 0) c = (c * (n - i + 1)) / i;
      const p = c / 2 ** n;
      if (i < k) below += p; else if (i === k) at = p;
    }
    return below + at / 2;
  }
  // Where this score sits among your own earlier runs (0 = lowest, 1 = above all of them).
  function selfRank(score, past) {
    if (!past || !past.length) return null;
    const lower = past.filter((s) => s < score).length, same = past.filter((s) => s === score).length;
    return (lower + same / 2) / past.length;
  }
  // You and the three machines on the same rounds, best first; ties share a place.
  function podium(rows) {
    const sorted = rows.slice().sort((a, b) => b[1] - a[1]);
    let place = 0, prev = null;
    return sorted.map((r, i) => { if (r[1] !== prev) { place = i + 1; prev = r[1]; } return { name: r[0], right: r[1], place, key: r[2] }; });
  }
  const rankName = (share) => (share >= 0.97 ? "Legend" : share >= 0.9 ? "Elite" : share >= 0.75 ? "Sharp" : share >= 0.5 ? "Steady" : share >= 0.25 ? "Learning" : "Unlucky");

  window.WPArcade = { pip, say, LINES, HISTORY, history, stretchFact, card, coinBeat, selfRank, podium, rankName };
})();
