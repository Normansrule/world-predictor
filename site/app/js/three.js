// Higher, about the same, or lower: a week-ahead forecast as three chances that add up to 100%,
// with what "about the same" means for that series spelled out. Reads the `three` field that
// psychohistory.three adds to each of the Track record's newest calls (D.tally.now), and the
// settled three-way record (D.tally.three). Used on Today, the Track record, series pages and
// Your city.
(function () {
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const pct = (v) => Math.round(v * 100) + "%";
  // How each kind of series says its three outcomes.
  const WORDS = {
    price: ["Higher", "About the same", "Lower"],
    talk: ["More in the news", "About the same", "Less in the news"],
    interest: ["More attention", "About the same", "Less attention"],
    temp: ["Warmer", "About the same", "Cooler"],
    ice: ["Grows", "About the same", "Shrinks"],
    count: ["More", "About the same", "Fewer"],
    share: ["Rises", "About the same", "Falls"],
  };
  const KEYS = ["higher", "same", "lower"];
  const SHORT = ["Up", "Same", "Down"];  // the compact line under a card's bar
  const words = (kind) => WORDS[kind] || WORDS.price;

  // "within ±0.6%" or "within ±1.2 °C": the edge of "about the same", in the series' own terms.
  function within(t) {
    if (t.abs) return `within ±${t.t >= 10 ? Math.round(t.t) : t.t.toFixed(1)} °C`;
    const p = t.t * 100;
    return `within ±${p >= 10 ? Math.round(p) : p >= 1 ? p.toFixed(1) : p.toFixed(2)}%`;
  }

  // The bar: three segments sized by chance, the likeliest one marked, labels underneath.
  function bar(c, opts = {}) {
    const t = c && c.three;
    if (!t) return "";
    const w = words(c.kind), top = KEYS.reduce((a, k) => (t[k] > t[a] ? k : a), "higher");
    const label = KEYS.map((k, i) => `${w[i]} ${t[k]}%`).join(", ");
    const seg = KEYS.map((k, i) => `<span class="th-seg th-${k}${k === top ? " top" : ""}" style="flex-grow:${Math.max(t[k], 0.5)}" title="${esc(w[i])}: ${t[k]}%">${t[k] >= 12 ? t[k] + "%" : ""}</span>`).join("");
    const legend = KEYS.map((k, i) => `<span class="th-l th-${k}${k === top ? " top" : ""}"><i aria-hidden="true"></i>${esc(w[i])} <b>${t[k]}%</b></span>`).join("");
    return `<div class="th${opts.compact ? " compact" : ""}" role="img" aria-label="${esc(c.name || "")}: ${esc(label)}. About the same means ${esc(within(t))}.">
      <div class="th-bar" aria-hidden="true">${seg}</div>
      ${opts.compact ? `<p class="th-mini" aria-hidden="true">${KEYS.map((k, i) => `<span class="${k === top ? "top" : ""}">${esc(SHORT[i])} ${t[k]}%</span>`).join(" · ")}</p>` : `<div class="th-legend" aria-hidden="true">${legend}</div>`}
      ${opts.compact ? "" : `<p class="th-note">“About the same” here means ${esc(within(t))} of ${esc(fmtLast(t, c.kind))}, half its typical week${t.own ? "" : " (borrowed from its area until it has five settled weeks of its own)"}.</p>`}</div>`;
  }

  function fmtLast(t, kind) {
    const v = t.last;
    if (v === undefined || v === null) return "the last value";
    if (t.abs) return `${v.toFixed(1)} °C`;
    const n = Math.abs(v) >= 1000 ? Math.round(v).toLocaleString() : Math.abs(v) >= 10 ? v.toFixed(1) : v.toPrecision(3);
    return kind === "price" ? `today's ${n}` : `the latest ${n}`;
  }

  // The settled record of three-way calls: likeliest outcome against a blind pick and against habit,
  // and each outcome's average chance against how often it happened.
  function record(R) {
    if (!R || !R.n) return "";
    const H = R.habit, beat = H && H.model > H.share, AREA = { markets: "Markets", news: "World news", politics: "Politics", tech: "Technology", weather: "Weather" };
    const rows = KEYS.map((k, i) => `<tr><th scope="row"><span class="th-dot th-${k}"></span>${["Higher", "About the same", "Lower"][i]}</th><td>${pct(R.said[k])}</td><td>${pct(R.happened[k])}</td></tr>`).join("");
    const areas = Object.entries(R.areas || {}).map(([d, a]) => `<li><b>${esc(AREA[d] || d)}</b>: ${a.hit} of ${a.n} (${pct(a.share)})${a.habit ? `; habit ${pct(a.habit.share)} on ${a.habit.n} of them, the forecast ${pct(a.habit.model)}${a.habit.share > a.habit.model ? ` <span class="th-warn">habit wins here</span>` : ""}` : ""}</li>`).join("");
    return `<section class="block th-rec" aria-labelledby="th-h"><header class="bh"><div><h2 id="th-h">Higher, about the same or lower: how it has done</h2>
      <p>Every week-ahead forecast also gives three chances. Here is how those have held up, each one checked with only what was known when it was made.</p></div></header>
      <div class="th-rec-grid">
        <div class="th-big"><b>${R.hit} of ${R.n}</b><span>times the likeliest of the three happened (${pct(R.share)})</span>
          <small>A blind pick among three is right about 33% of the time.${H ? ` A harder guess, “do what this series usually does”, was right ${pct(H.share)} on the ${H.n} calls where it could be made; the forecast got ${pct(H.model)} of those${beat ? "" : ", so it is not ahead of habit yet"}.` : ""}</small></div>
        <table class="dense th-cal"><caption>Said against happened, on average</caption><thead><tr><th></th><th>It said</th><th>It happened</th></tr></thead><tbody>${rows}</tbody></table>
      </div>
      ${areas ? `<ul class="th-areas">${areas}</ul>` : ""}
      <p class="note">“About the same” is a move smaller than half of that series' typical week, set only from weeks settled before each forecast. When the chances it gives match how often things happen, you can read them at face value.</p></section>`;
  }

  // Movers and sleepers: this week's calls ranked by the chance of a real move (higher or lower by
  // more than half the series' usual week) against the chance it stays about the same. Each series is
  // measured against its own normal, so a quiet currency and a jumpy coin are ranked fairly.
  function movers(D, n = 5) {
    const T = (D && D.tally) || {}, R = T.three, own = (R && R.series) || {};
    const list = (T.now || []).filter((c) => c.three && c.kind !== "rain");
    if (list.length < 2 * n) return "";
    const move = (c) => c.three.higher + c.three.lower;
    // One per area first, so the lists are not five currencies or five news topics in a row; then the rest.
    const spread = (sorted, skip = new Set()) => {
      const out = [], seen = new Set();
      for (const c of sorted) if (out.length < n && !skip.has(c.id) && !seen.has(c.domain)) { out.push(c); seen.add(c.domain); }
      for (const c of sorted) if (out.length < n && !skip.has(c.id) && !out.includes(c)) out.push(c);
      return out;
    };
    const top = spread([...list].sort((a, b) => move(b) - move(a) || a.name.localeCompare(b.name)));
    const calm = spread([...list].sort((a, b) => b.three.same - a.three.same || a.name.localeCompare(b.name)), new Set(top.map((c) => c.id)));
    const row = (c, stay) => {
      const t = c.three, w = words(c.kind), up = t.higher >= t.lower, r = own[c.id];
      const lean = stay ? `${t.same}% about the same` : `${move(c) >= 99 ? "Almost surely" : move(c) + "%"} a real move; likelier: ${up ? esc(w[0].toLowerCase()) : esc(w[2].toLowerCase())}`;
      return `<li><a href="#series/${encodeURIComponent(c.id)}" style="--c:var(--${esc(c.domain)})"><span class="mv-n">${esc(c.name)}</span>
        <span class="mv-p">${lean}</span>${bar(c, { compact: true })}${r && r[0] >= 3 ? `<small class="mv-r">its three-way record: ${r[1]} of ${r[0]}</small>` : ""}</a></li>`;
    };
    const day = T.now[0] && T.now[0].target;
    return `<section class="block mv" aria-labelledby="mv-h"><header class="bh"><div><h2 id="mv-h">Movers and sleepers</h2>
      <p>What is most likely to make a real move by ${esc(day ? new Date(day + "T12:00:00Z").toLocaleDateString(undefined, { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" }) : "next week")}, and what is most likely to stay put.</p></div></header>
      <div class="mv-grid"><div><h3>Most likely to move</h3><ol class="mv-list">${top.map((c) => row(c, false)).join("")}</ol></div>
        <div><h3>Most likely to stay put</h3><ol class="mv-list">${calm.map((c) => row(c, true)).join("")}</ol></div></div>
      ${moversRecord(R && R.movers)}
      <p class="note">A real move means more than half of that series' typical week, so each one is measured against its own normal.${R && R.n ? ` Across every settled call so far, the likeliest of the three happened ${pct(R.share)} of the time, where a blind pick gets about 33%.` : ""}</p></section>`;
  }

  // How the two lists did in past weeks, picked by the same rule from the calls made then.
  function moversRecord(M) {
    if (!M || !M.weeks) return "";
    const [m, mn] = M.move, [st, sn] = M.stay;
    const ahead = (a, b) => (a > b + 0.02 ? "better than" : a < b - 0.02 ? "worse than" : "about the same as");
    return `<p class="mv-rec"><b>How these lists have done</b> over ${M.weeks} settled week${M.weeks === 1 ? "" : "s"}: of the series named most likely to move, <b>${m} of ${mn}</b> made a real move (${pct(m / mn)}), ${ahead(m / mn, M.base_move)} the ${pct(M.base_move)} of all series that did; of those named most likely to stay put, <b>${st} of ${sn}</b> stayed about the same (${pct(st / sn)}), ${ahead(st / sn, M.base_stay)} the ${pct(M.base_stay)} of all series.</p>`;
  }

  // One series' newest settled three-way calls: what it said (three slices) and what happened (marked).
  function history(D, id, kind) {
    const R = D && D.tally && D.tally.three, rows = R && R.recent && R.recent[id];
    if (!rows || !rows.length) return "";
    const w = words(kind), when = (d) => new Date(d + "T12:00:00Z").toLocaleDateString(undefined, { day: "numeric", month: "short", timeZone: "UTC" });
    const li = rows.map(([d, h, sm, l, was]) => {
      const t = { higher: h, same: sm, lower: l }, top = KEYS.reduce((a, k) => (t[k] > t[a] ? k : a), "higher"), ok = top === was, i = KEYS.indexOf(was);
      return `<li class="${ok ? "ok" : "no"}"><span class="th-hd">${esc(when(d))}</span><span class="th-hbar" aria-hidden="true">${KEYS.map((k) => `<i class="th-${k}${k === was ? " was" : ""}" style="flex-grow:${Math.max(t[k], 1)}"></i>`).join("")}</span>
        <span class="th-hw">${ok ? "✓" : "✗"} ${esc(w[i])} <small>(it gave ${t[was]}%)</small></span></li>`;
    }).join("");
    return `<details class="th-hist"><summary>Its last ${rows.length} three-way calls, and what happened</summary><ol>${li}</ol>
      <p class="dim">Each bar is what it said (higher, about the same, lower); the outlined slice is what happened. A ✓ means the likeliest one happened.</p></details>`;
  }

  // One series' own three-way record, as a sentence for its page.
  function mine(D, id) {
    const R = D && D.tally && D.tally.three, r = R && R.series && R.series[id];
    if (!r || !r[0]) return "";
    const s = r[1] / r[0];
    return `<p class="th-mine">Its three-way calls here: the likeliest happened <b>${r[1]} of ${r[0]}</b> times (${pct(s)}).${r[0] < 5 ? " Too few to judge yet." : s > 0.4 ? " Better than a blind pick (about 33%)." : " No better than a blind pick so far, so read these chances lightly."}</p>`;
  }

  window.WPThree = { bar, record, within, words, movers, mine, history };
})();
