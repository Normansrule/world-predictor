// The arcade side of Call It: Pip (the game's own bunny mascot, drawn here in SVG), what Pip says, short
// history cards for the stretch just revealed, and the honest yardsticks for a run (coin flippers and
// your own past runs). Kept apart from play.js so it can be tested on its own.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // ---------- Pip ----------
  // Pip is a round little bunny with arrow ears: an ear standing up carries a green up-arrow, a floppy
  // ear a red down-arrow, so Pip's ears always say "higher" or "lower". Moods: idle (one ear up, one
  // down: undecided), happy, wow, sad, think. `dir` (+1 / -1) sets both ears to what a chart really did.
  // Drawn from plain shapes for this app; it is its own character.
  const EARS = { idle: [-8, 118], happy: [-14, 14], wow: [-6, 6], sad: [-118, 118], think: [-12, 48] };
  function ear(x, y, angle, side) {
    const down = Math.abs(angle) > 90, col = down ? "#ff5d73" : "#2fcf8b";
    return `<g class="pp-ear pp-ear-${side}" transform="translate(${x} ${y}) rotate(${angle})">
      <rect x="-9.5" y="-40" width="19" height="46" rx="9.5" class="pp-fur pp-line"/>
      <rect x="-5.5" y="-34" width="11" height="34" rx="5.5" class="pp-inner"/>
      <path d="M0 -31 L-5.2 -22 L-1.7 -22 L-1.7 -8 L1.7 -8 L1.7 -22 L5.2 -22 Z" fill="${col}" class="pp-arr"/></g>`;
  }
  // Pip's wardrobe: little extras earned by levelling up in Call It. Purely for fun: nothing to buy, nothing
  // that changes a score. `lvl` is the level index (0 = level 1) that unlocks each one.
  const OUTFITS = [
    { key: "none", name: "Just Pip", lvl: 0 },
    { key: "flower", name: "Flower crown", lvl: 1 },
    { key: "party", name: "Party hat", lvl: 2 },
    { key: "glasses", name: "Reading glasses", lvl: 3 },
    { key: "phones", name: "Headphones", lvl: 4 },
    { key: "bow", name: "Bow tie", lvl: 5 },
    { key: "crown", name: "Golden crown", lvl: 6 },
  ];
  let worn = "none";
  const dress = (k) => { worn = OUTFITS.some((o) => o.key === k) ? k : "none"; return worn; };
  const flower = (x, y, c) => `<g class="pp-flower"><circle cx="${x - 2.6}" cy="${y}" r="2.8" fill="${c}"/><circle cx="${x + 2.6}" cy="${y}" r="2.8" fill="${c}"/><circle cx="${x}" cy="${y - 2.6}" r="2.8" fill="${c}"/><circle cx="${x}" cy="${y + 2.6}" r="2.8" fill="${c}"/><circle cx="${x}" cy="${y}" r="1.8" fill="#ffd166"/></g>`;
  const WEAR = {
    none: "",
    flower: `<path d="M34 50 Q60 28 86 50" class="pp-vine"/>${flower(37, 48, "#ff9ec7")}${flower(48, 39, "#b8a6ff")}${flower(60, 35.5, "#ff9ec7")}${flower(72, 39, "#8fe3c0")}${flower(83, 48, "#b8a6ff")}`,
    party: `<path d="M48 41 L60 10 L72 41 Q60 45 48 41Z" class="pp-hat pp-line"/><path d="M53.5 28 L66.5 28 M51 35 L69 35" class="pp-stripe"/><circle cx="60" cy="10" r="4" class="pp-pom"/>`,
    glasses: `<circle cx="46" cy="66" r="10.5" class="pp-lens"/><circle cx="74" cy="66" r="10.5" class="pp-lens"/><path d="M56.5 64 Q60 61 63.5 64" class="pp-frame"/><path d="M35.5 64 L31 61 M84.5 64 L89 61" class="pp-frame"/>`,
    phones: `<path d="M31 66 Q28 30 60 30 Q92 30 89 66" class="pp-band"/><rect x="23" y="56" width="12" height="20" rx="5" class="pp-cup pp-line"/><rect x="85" y="56" width="12" height="20" rx="5" class="pp-cup pp-line"/>`,
    bow: `<path d="M60 91 L46 84 L46 98 Z" class="pp-bow pp-line"/><path d="M60 91 L74 84 L74 98 Z" class="pp-bow pp-line"/><circle cx="60" cy="91" r="3.6" class="pp-bow pp-line"/>`,
    crown: `<path d="M44 41 L42 22 L51 31 L60 17 L69 31 L78 22 L76 41 Q60 45 44 41Z" class="pp-crown pp-line"/><circle cx="60" cy="34" r="2.6" class="pp-gem"/><circle cx="50" cy="36" r="1.8" class="pp-gem g2"/><circle cx="70" cy="36" r="1.8" class="pp-gem g2"/>`,
  };
  function pip(mood = "idle", size = 96, dir = 0, outfit = worn) {
    let [l, r] = EARS[mood] || EARS.idle;
    if (dir > 0) [l, r] = [-10, 10]; else if (dir < 0) [l, r] = [-118, 118];
    const ink = "pp-ink";
    const eyes = {
      happy: `<path d="M40 66 Q46 59 52 66" class="${ink}"/><path d="M68 66 Q74 59 80 66" class="${ink}"/>`,
      sad: `<circle cx="46" cy="66" r="6.5" class="pp-eye"/><circle cx="74" cy="66" r="6.5" class="pp-eye"/><circle cx="44.5" cy="64" r="2" class="pp-glint"/><circle cx="72.5" cy="64" r="2" class="pp-glint"/>
        <path d="M39 58.5 L51 55.5" class="${ink} thin"/><path d="M81 58.5 L69 55.5" class="${ink} thin"/><path d="M83 72 q4 7 0 9 q-4 -2 0 -9z" class="pp-drop"/>`,
      wow: `<circle cx="46" cy="65" r="8.5" class="pp-eye"/><circle cx="74" cy="65" r="8.5" class="pp-eye"/><circle cx="43.5" cy="62" r="3" class="pp-glint"/><circle cx="71.5" cy="62" r="3" class="pp-glint"/><circle cx="49" cy="68.5" r="1.4" class="pp-glint"/><circle cx="77" cy="68.5" r="1.4" class="pp-glint"/>`,
      think: `<circle cx="47" cy="64" r="6.5" class="pp-eye"/><circle cx="75" cy="64" r="6.5" class="pp-eye"/><circle cx="49" cy="61.5" r="2" class="pp-glint"/><circle cx="77" cy="61.5" r="2" class="pp-glint"/>`,
      idle: `<g class="pp-blink"><circle cx="46" cy="66" r="7" class="pp-eye"/><circle cx="74" cy="66" r="7" class="pp-eye"/><circle cx="43.8" cy="63.5" r="2.4" class="pp-glint"/><circle cx="71.8" cy="63.5" r="2.4" class="pp-glint"/><circle cx="48" cy="68.5" r="1.1" class="pp-glint"/><circle cx="76" cy="68.5" r="1.1" class="pp-glint"/></g>`,
    };
    const mouth = {
      happy: `<path d="M54 77 Q60 87 66 77 Z" class="pp-open"/><rect x="57.6" y="77" width="4.8" height="3.6" rx="1" class="pp-tooth"/>`,
      wow: `<ellipse cx="60" cy="81" rx="4" ry="5" class="pp-open"/>`,
      sad: `<path d="M55 82 Q60 78 65 82" class="${ink} thin"/>`,
      think: `<path d="M56 79 Q60 80 65 77" class="${ink} thin"/>`,
      idle: `<path d="M54 77 Q57 81 60 77 Q63 81 66 77" class="${ink} thin"/>`,
    };
    const extra = mood === "happy" || mood === "wow"
      ? `<path d="M12 40 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z" class="pp-star"/><path d="M104 30 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z" class="pp-star"/>`
      : mood === "think" ? `<circle cx="100" cy="48" r="3" class="pp-dot"/><circle cx="108" cy="38" r="4.5" class="pp-dot"/>` : "";
    const say = mood === "idle" ? "ready, one ear up and one down" : dir > 0 ? `${mood}, both ears up` : dir < 0 ? `${mood}, both ears down` : mood;
    return `<svg class="pip pip-${mood}" viewBox="0 0 120 120" width="${size}" height="${size}" role="img" aria-label="Pip the bunny, the Call It mascot, ${say}${outfit && outfit !== "none" ? ", wearing a " + (OUTFITS.find((o) => o.key === outfit) || { name: "" }).name.toLowerCase() : ""}">
      <ellipse cx="60" cy="114" rx="30" ry="4.5" class="pp-shadow"/>
      <g class="pp-bob">
        <circle cx="88" cy="100" r="8" class="pp-tail pp-line"/>
        ${ear(Math.abs(l) > 90 ? 37 : 45, Math.abs(l) > 90 ? 50 : 40, l, "l")}${ear(Math.abs(r) > 90 ? 83 : 75, Math.abs(r) > 90 ? 50 : 40, r, "r")}
        <ellipse cx="60" cy="98" rx="25" ry="15" class="pp-fur pp-line"/>
        <ellipse cx="60" cy="102" rx="14" ry="8" class="pp-belly"/>
        <circle cx="60" cy="66" r="30" class="pp-fur pp-line"/>
        <path d="M36 86 Q60 96 84 86 L82 92 Q60 101 38 92 Z" class="pp-scarf"/><path d="M74 92 l6 12 l7 -4 l-5 -10z" class="pp-scarf"/>
        <ellipse cx="36" cy="75" rx="6" ry="3.6" class="pp-cheek"/><ellipse cx="84" cy="75" rx="6" ry="3.6" class="pp-cheek"/>
        ${eyes[mood] || eyes.idle}
        <path d="M57.4 72.5 Q60 71 62.6 72.5 Q60 76 57.4 72.5z" class="pp-nose"/>
        ${mouth[mood] || mouth.idle}
        <ellipse cx="49" cy="111" rx="9" ry="4.6" class="pp-fur pp-line"/><ellipse cx="71" cy="111" rx="9" ry="4.6" class="pp-fur pp-line"/>
        ${WEAR[outfit] || ""}
      </g>${extra}</svg>`;
  }

  // What Pip says. Encouraging, never pushy: no "don't lose your streak", no countdowns to come back.
  const LINES = {
    hello: ["Hi, I'm Pip! My ears point the way: up for higher, down for lower. Every chart here really happened. Let's see what you can read in it.", "Real charts, hidden endings. Shall we?", "No future-guessing here: just the past, revealed the moment you call it."],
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

  window.WPArcade = { pip, EARS, OUTFITS, dress, WEAR, say, LINES, HISTORY, history, stretchFact, card, coinBeat, selfRank, podium, rankName };
})();
