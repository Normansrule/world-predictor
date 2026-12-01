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

  window.WPThree = { bar, record, within, words };
})();
