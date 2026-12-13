// Stocks desk: one screen for stocks and stock indexes only. For each one it shows the call every method
// makes for tomorrow, next week, next month and next year (up or down), with that method's measured chance
// of being right on that stock at that distance, and a scoreboard of every method across all stocks.
// Reads data/stocks.json (written by `psychohistory stocks`), loaded when the tab first opens.
// Every number is from walk-forward tests: each call used only prices known on its own day.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const pct = (x, d = 0) => (x == null || !isFinite(x) ? "–" : `${(x * 100).toFixed(d)}%`);
  const MODELS = new Set(["timesfm-2.5", "seldon", "radiant"]);
  const COLOR = { "timesfm-2.5": "var(--tfm)", seldon: "var(--seldon)", radiant: "var(--radiant)", up: "var(--ink-2)", crowd: "var(--you)", combined: "var(--markets)" };
  const BLURB = {
    up: "Always says up. Stocks have risen more often than not, so this is the bar to beat.",
    drift: "A random walk with drift: up if the stock rose on average over the past year.",
    momentum: "Up if the last 12 months (skipping the latest month) went up. Winners keep winning, sometimes.",
    reversion: "Bets that the last month's move undoes itself. Losers bounce, sometimes.",
    crossover: "Up when the 50-day average is above the 200-day average.",
    arima: "A small ARIMA(1,0,1)-style fit on daily returns from the last two years.",
    garch: "GARCH volatility timing: up when today's estimated risk is below normal.",
    crowd: "Behavioral finance: fear and greed (VIX), herding (how many stocks move together) and overreaction.",
    combined: "Learns how much to trust each rule, refitted each year on calls already settled.",
    "timesfm-2.5": "Google's TimesFM, scored on its replayed race windows.",
    seldon: "Our own forecaster, now anchored to each stock's long-run drift.",
    radiant: "Our second forecaster, also anchored to the long-run drift.",
  };
  const KEY = "wp-stocks-v1";  // remembers the chosen stock and distance in this browser only
  const state = (() => { try { return Object.assign({ id: null, frame: "month", mood: "all" }, JSON.parse(localStorage.getItem(KEY)) || {}); } catch (e) { return { id: null, frame: "month", mood: "all" }; } })();
  const keep = () => { try { localStorage.setItem(KEY, JSON.stringify({ id: state.id, frame: state.frame, mood: state.mood })); } catch (e) {} };
  // The scoreboard to read: every day, or only the calm or only the fearful days (the VIX on the day of each call).
  const boardOf = (p) => (state.mood !== "all" && (p.moods || {})[state.mood] ? p.moods[state.mood] : p.board);
  function moodBar(p) {
    if (!p.moods || !Object.keys(p.moods).length) return "";
    if (state.mood !== "all" && !p.moods[state.mood]) state.mood = "all";
    const now = p.mood_now;
    const chips = [["all", "All days"], ...Object.entries(p.mood_names || {}).filter(([k]) => p.moods[k])]
      .map(([k, n]) => `<button data-mood="${k}" aria-pressed="${state.mood === k}">${esc(n)}${now && now.mood === k ? " · today" : ""}</button>`).join("");
    return `<div class="st-moods" role="group" aria-label="Which days to score">${chips}</div>
      ${now ? `<p class="st-now">On ${esc(new Date(now.date + "T12:00:00Z").toLocaleDateString(undefined, { day: "numeric", month: "long", year: "numeric" }))} the VIX "fear gauge" closed at <b>${now.vix.toFixed(1)}</b>: a <b>${now.mood === "fear" ? "fearful" : "calm"}</b> market by the ${p.fear_at} line. Pick its scoreboard to see who has done best on days like it.</p>` : ""}`;
  }
  let cache = null;

  function load() {
    if (!cache) cache = fetch("data/stocks.json", { cache: "no-cache" }).then((r) => (r.ok ? r.json() : null)).catch(() => null);
    return cache;
  }

  const price = (v) => Number(v).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  // What a stock really did over the stretch its sparkline covers (about three months of trading days).
  function moved(vals) {
    if (!vals || vals.length < 2 || !vals[0]) return "";
    const ch = vals[vals.length - 1] / vals[0] - 1;
    return `<span class="st-moved ${ch >= 0 ? "u" : "d"}">${ch >= 0 ? "+" : "−"}${Math.abs(ch * 100).toFixed(1)}%</span>`;
  }
  function spark(vals, w = 160, h = 40) {
    if (!vals || vals.length < 2) return "";
    const lo = Math.min(...vals), hi = Math.max(...vals);
    const pts = vals.map((v, i) => `${((i / (vals.length - 1)) * w).toFixed(1)},${(h - 3 - ((v - lo) / (hi - lo || 1)) * (h - 6)).toFixed(1)}`).join(" ");
    const up = vals[vals.length - 1] >= vals[0];
    return `<svg class="st-spark${w < 160 ? " mini" : ""}" viewBox="0 0 ${w} ${h}" aria-hidden="true"><polyline points="${pts}" style="stroke:var(--${up ? "up" : "down"})"/></svg>`;
  }

  // The scoreboard: every method's hit rate over all stocks at one distance, with "always up" as the bar.
  function board(p) {
    const b = boardOf(p)[state.frame] || {}, late = state.mood === "all" ? (p.lately || {})[state.frame] || {} : {};
    const upBar = b.up ? b.up[0] / b.up[1] : null, raceBar = b.up_race ? b.up_race[0] / b.up_race[1] : null;
    const rows = p.order.filter((m) => b[m] && b[m][1]).map((m) => ({ m, hit: b[m][0] / b[m][1], n: b[m][1] }));
    rows.sort((a, b2) => b2.hit - a.hit);
    const lo = 0.4, hi = Math.max(0.62, ...rows.map((r) => r.hit)) + 0.02;
    const x = (v) => (((v - lo) / (hi - lo)) * 100).toFixed(1);
    const line = (v, cls, label) => (v == null ? "" : `<i class="st-mark ${cls}" style="left:${x(v)}%" title="${esc(label)}"></i>`);
    return `<div class="st-board" role="table" aria-label="Every method across all stocks">
      ${rows.map((r) => {
        const bar = MODELS.has(r.m) ? raceBar : upBar;
        const beat = bar == null ? "" : r.hit > bar + 0.002 ? "beat" : r.hit < bar - 0.002 ? "miss" : "tie";
        return `<div class="st-row ${beat}" role="row"><span role="cell" class="st-nm">${esc(p.names[r.m] || r.m)}${MODELS.has(r.m) ? " <small>AI</small>" : ""}</span>
          <span role="cell" class="st-track"><b style="width:${x(r.hit)}%;background:${COLOR[r.m] || "var(--ink-3)"}"></b>${line(bar, MODELS.has(r.m) ? "race" : "up", "Always up")}</span>
          <span role="cell" class="st-v">${pct(r.hit, 1)}<small>${r.n.toLocaleString()} calls</small>${late[r.m] && late[r.m][1] ? lately(late[r.m][0] / late[r.m][1], r.hit) : ""}</span></div>`;
      }).join("")}
    </div>
    <p class="st-k"><i class="st-mark up"></i> Always up, all days · <i class="st-mark race"></i> Always up on the days the AI models were tested (they were tested on fewer days, so they get their own fair bar).${(p.lately_from || {})[state.frame] && Object.keys(late).length ? ` "12 mo" is the same score on the newest year of calls with a known answer (made since ${esc(p.lately_from[state.frame])}); one year is a small sample, so it swings more than the long record.` : ""}</p>`;
  }

  // The last twelve months beside the long record: green when it held up or better, red when it slipped.
  function lately(v, all) {
    const cls = v >= all + 0.005 ? "u" : v <= all - 0.005 ? "d" : "";
    return `<small class="st-late ${cls}" title="Right this often over the last 12 months">12 mo ${pct(v, 1)}</small>`;
  }
  function verdict(p) {
    const b = boardOf(p)[state.frame] || {};
    if (!b.up) return "";
    const up = b.up[0] / b.up[1];
    const better = p.order.filter((m) => !MODELS.has(m) && m !== "up" && b[m] && b[m][0] / b[m][1] > up + 0.002);
    const fr = (p.frames.find((f) => f[0] === state.frame) || [])[1] || state.frame;
    const on = state.mood === "fear" ? " on fearful days" : state.mood === "calm" ? " on calm days" : "";
    return (better.length
      ? `<p class="st-verdict">${esc(fr)}: ${better.map((m) => `<b>${esc(p.names[m])}</b>`).join(", ")} beat always up across all stocks${on} since ${esc(p.since.slice(0, 4))}.</p>`
      : `<p class="st-verdict">${esc(fr)}: <b>nothing beat "always up"</b> across all stocks${on} since ${esc(p.since.slice(0, 4))}. That is the honest result: stocks drift upward, and no rule here reliably calls the wiggles around that drift.</p>`)
      + (state.mood === "all" ? recentLine(p, fr) : moodLine(p, fr));
  }
  // On calm or fearful days only: how many calls that is, and how always up fared there against all days.
  function moodLine(p, fr) {
    const b = boardOf(p)[state.frame] || {}, all = p.board[state.frame] || {};
    if (!b.up || !all.up) return "";
    const share = b.up[1] / all.up[1];
    return `<p class="st-recent">${esc(fr)}, ${state.mood === "fear" ? "fearful" : "calm"} days only: ${pct(share)} of all calls. Always up was right ${pct(b.up[0] / b.up[1], 1)} of the time on these days against ${pct(all.up[0] / all.up[1], 1)} on all days.${state.mood === "fear" ? " Fearful stretches are few and bunched together, so these numbers rest on far fewer separate episodes than the call count suggests." : ""}</p>`;
  }
  // Who has led over the last twelve months, against always up over the same calls.
  function recentLine(p, fr) {
    const L = (p.lately || {})[state.frame];
    if (!L || !L.up || !L.up[1]) return "";
    const up = L.up[0] / L.up[1];
    const lead = Object.keys(L).filter((m) => !MODELS.has(m) && m !== "up_race" && L[m][1] >= 100).map((m) => [m, L[m][0] / L[m][1]]).sort((a, b) => b[1] - a[1])[0];
    if (!lead) return "";
    return lead[0] === "up" || lead[1] <= up + 0.002
      ? `<p class="st-recent">Over the last 12 months, always up was right ${pct(up, 1)} of the time and still no rule beat it (the AI models were tested on fewer days; see their own bars).</p>`
      : `<p class="st-recent">Over the last 12 months, <b>${esc(p.names[lead[0]] || lead[0])}</b> led at ${pct(lead[1], 1)} against ${pct(up, 1)} for always up. One good year is not a record: check it against the long run above.</p>`;
  }

  function grid(p, s) {
    const cols = p.frames;
    const rows = p.order.filter((m) => cols.some(([f]) => s.cells[f] && s.cells[f][m]));
    const best = {};
    for (const [f] of cols) {
      const c = s.cells[f] || {};
      best[f] = Math.max(...Object.values(c).map((v) => v[1] ?? 0));
    }
    const cell = (f, m) => {
      const v = (s.cells[f] || {})[m];
      if (!v) return `<td class="st-na" title="Not tested at this distance">·</td>`;
      const [call, chance, n, hit] = v;
      const arrow = call > 0 ? "▲" : call < 0 ? "▼" : "–";
      const top = chance >= best[f] - 1e-9 ? " top" : "";
      return `<td class="st-c ${call > 0 ? "u" : "d"}${top}" title="${esc(p.names[m])}: ${call > 0 ? "up" : "down"}. Right ${hit} of ${n} past calls on this stock at this distance; shrunk toward its all-stocks record.">
        <span class="st-a">${arrow}</span> ${pct(chance)}<small>${n.toLocaleString()}</small></td>`;
    };
    return `<table class="st-grid"><thead><tr><th>Method</th>${cols.map(([, t]) => `<th>${esc(t)}</th>`).join("")}</tr></thead><tbody>
      ${rows.map((m) => `<tr><th><span class="st-dot" style="background:${COLOR[m] || "var(--ink-3)"}"></span>${esc(p.names[m] || m)}<small>${esc(BLURB[m] || "")}</small></th>${cols.map(([f]) => cell(f, m)).join("")}</tr>`).join("")}
    </tbody></table>`;
  }

  // The plain answer for one stock: what most methods say, weighted by how often each has been right.
  function consensus(p, s, f) {
    const c = s.cells[f] || {};
    let up = 0, down = 0;
    for (const [, v] of Object.entries(c)) {
      const w = Math.max(0, (v[1] ?? 0.5) - 0.5);
      if (v[0] > 0) up += w; else if (v[0] < 0) down += w;
    }
    if (up + down === 0) return { dir: 0, share: 0.5 };
    const dir = up >= down ? 1 : -1, same = Object.values(c).filter((v) => v[0] === dir);
    // best: the best measured record among the methods calling that way, a real hit rate, not a vote count
    return { dir, share: Math.max(up, down) / (up + down), best: Math.max(...same.map((v) => v[1] ?? 0)), agree: same.length, of: Object.keys(c).length };
  }

  function detail(p) {
    const s = p.markets.find((m) => m.id === state.id) || p.markets[0];
    if (!s) return "";
    state.id = s.id;
    const heads = p.frames.map(([f, t]) => {
      const c = consensus(p, s, f);
      return `<div class="st-h ${c.dir > 0 ? "u" : c.dir < 0 ? "d" : ""}"><span>${esc(t)}</span><b>${c.dir > 0 ? "▲ Up" : c.dir < 0 ? "▼ Down" : "–"}</b><small>${c.best ? `right ${pct(c.best)} of the time before · ` : ""}${c.agree ?? 0} of ${c.of ?? 0} methods agree</small></div>`;
    }).join("");
    return `<div class="st-detail"><header><div><h3>${esc(s.title)}</h3><p>${price(s.last)} on ${esc(s.date)} · ${moved(s.spark)} over about three months</p></div>${spark(s.spark)}</header>
      <div class="st-heads">${heads}</div>
      <div class="st-scroll">${grid(p, s)}</div>
      <p class="st-n">Each cell is the method's call (▲ up, ▼ down) and its chance of being right: how often that method was right on this stock at that distance since ${esc(p.since.slice(0, 4))}, pulled toward its all-stocks record when it has few calls. The small number is how many past calls that rests on. Bold cells are the best record in each column. The AI models were replayed on fewer days and have no one-year test yet.</p></div>`;
  }

  // All stocks in one table: the trusted vote at each distance, strongest month call first.
  function glance(p) {
    const rows = p.markets.map((s) => ({ s, v: p.frames.map(([f]) => consensus(p, s, f)) }));
    const strength = (c) => c.dir * c.share;
    const mi = Math.max(0, p.frames.findIndex(([f]) => f === state.frame));
    rows.sort((a, b) => strength(b.v[mi]) - strength(a.v[mi]));
    return `<table class="st-grid st-glance"><thead><tr><th>Stock</th><th>Last</th><th>Past 3 months</th>${p.frames.map(([, t]) => `<th>${esc(t)}</th>`).join("")}</tr></thead><tbody>
      ${rows.map(({ s, v }) => `<tr data-sid="${esc(s.id)}" tabindex="0" class="${s.id === state.id ? "on" : ""}"><th>${esc(s.title)}</th><td>${price(s.last)}</td><td class="st-past">${spark(s.spark, 72, 22)}${moved(s.spark)}</td>
        ${v.map((c) => `<td class="st-c ${c.dir > 0 ? "u" : c.dir < 0 ? "d" : ""}"><span class="st-a">${c.dir > 0 ? "▲" : c.dir < 0 ? "▼" : "–"}</span> ${pct(c.best)}<small>${c.agree ?? 0}/${c.of ?? 0} agree</small></td>`).join("")}</tr>`).join("")}
    </tbody></table>`;
  }

  function render(root) {
    root.innerHTML = `<header class="ph"><h2 id="stocks-h">Stocks desk</h2><span class="pm">Up or down, tomorrow to a year out, with every method's measured record</span></header><div class="st-body"><p class="st-load">Loading the stocks desk…</p></div>`;
    load().then((p) => {
      const body = root.querySelector(".st-body");
      if (!p || !p.markets || !p.markets.length) {
        body.innerHTML = `<div class="empty"><b>No stocks file yet.</b>It is written by <code>psychohistory stocks</code> on the next workflow run.</div>`;
        return;
      }
      const upOf = (f) => { const u = (p.board[f] || {}).up; return u ? u[0] / u[1] : null; };
      const draw = () => {
        body.innerHTML = `
          <section class="st-sec"><div class="st-tabs" role="tablist">${p.frames.map(([f, t]) => `<button role="tab" data-f="${f}" aria-selected="${f === state.frame}">${esc(t)}</button>`).join("")}</div>
            ${moodBar(p)}${verdict(p)}${board(p)}</section>
          <section class="st-sec"><h3 class="st-h3">Every stock at a glance</h3><div class="st-scroll">${glance(p)}</div>
            <p class="st-n">Each cell is the plain answer for that stock at that distance (▲ up or ▼ down, weighing each method by how far its record is above a coin flip), the best past hit rate among the methods saying so, and how many of them agree. "Past 3 months" is what really happened, not a forecast. Pick a row to see every method.</p></section>
          <section class="st-sec" id="st-one"><label class="st-pick">Stock <select>${p.markets.map((m) => `<option value="${esc(m.id)}"${m.id === state.id ? " selected" : ""}>${esc(m.title)}</option>`).join("")}</select></label>
            ${detail(p)}</section>
          <section class="st-sec st-notes"><h3>How to read this</h3>
            <p><b>Always up is the bar.</b> Stocks rose on ${pct(upOf("day"))} of days and ${pct(upOf("year"))} of years since ${esc(p.since.slice(0, 4))}. A method only knows something if it beats that.</p>
            <p><b>The well-known quant rules</b> (momentum, mean reversion, moving-average crossover, ARIMA, GARCH, random walk) are textbook versions, each run day by day with no peeking at later prices.</p>
            <p><b>Crowd psychology is behavioral finance, nothing more.</b> It reads fear and greed from the VIX, herding from how many stocks move together, and overreaction from sharp recent moves. There is no "quantum psychology" in it; that is not an established science, so the app makes no such claim.</p>
            <p><b>Calm and fearful days.</b> The scoreboard can be split by the VIX "fear gauge" on the day each call was made: under ${p.fear_at || 25} is calm, ${p.fear_at || 25} or more is fearful. That is known when the call is made, so it is a fair way to ask which method to trust in a market like today's.</p>
            <p><b>Seldon and Radiant since December.</b> Their market calls are anchored to each stock's long-run drift. Before, they were right less often than always up; now they are close to it. They still do not beat it.</p>
            <p>None of this is investment advice.</p></section>`;
        body.querySelectorAll(".st-tabs button").forEach((b) => b.addEventListener("click", () => { state.frame = b.dataset.f; keep(); draw(); }));
        body.querySelectorAll("[data-mood]").forEach((b) => b.addEventListener("click", () => { state.mood = b.dataset.mood; keep(); draw(); }));
        body.querySelector(".st-pick select").addEventListener("change", (e) => { state.id = e.target.value; keep(); draw(); });
        body.querySelectorAll("[data-sid]").forEach((tr) => tr.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); tr.click(); } }));
        body.querySelectorAll("[data-sid]").forEach((tr) => tr.addEventListener("click", () => {
          state.id = tr.dataset.sid; keep(); draw();
          const one = body.querySelector("#st-one"); if (one) one.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
        }));
      };
      draw();
    });
  }

  window.WPStocks = { render, load, consensus, glance };
})();
