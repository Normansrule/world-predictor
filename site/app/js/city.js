// Your city: next week's temperature call and the next rain call for one city, with how often
// those calls have been right there, on Today. The city is guessed from the device's time zone (no
// location prompt) and can be changed; the choice is kept on this device. Reads D.tally (now, days)
// and D.outlook (recent history), all already in the first load.
(function () {
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const day = (window.WPDate || ((o) => (s) => new Date(String(s).slice(0, 10) + "T12:00:00Z").toLocaleDateString(undefined, o)))({ weekday: "short", day: "numeric", month: "short", timeZone: "UTC" });
  const pct = (v) => Math.round(v * 100) + "%";
  const KEY = "wp.city";
  const read = () => { try { return localStorage.getItem(KEY) || ""; } catch (e) { return ""; } };
  const write = (v) => { try { localStorage.setItem(KEY, v); } catch (e) { /* private mode: nothing kept */ } };
  // Time zones to the nearest city the app forecasts, then the next nearest while a newer city has
  // no forecast yet. Anything else starts on the first city.
  const ZONES = {
    "Europe/London": "london", "Europe/Dublin": "london", "Europe/Lisbon": "london",
    "Europe/Paris": "paris", "Europe/Brussels": "paris", "Europe/Madrid": "madrid|paris", "Europe/Amsterdam": "paris", "Europe/Zurich": "paris", "Europe/Rome": "paris",
    "Europe/Berlin": "berlin|paris", "Europe/Vienna": "berlin|paris", "Europe/Prague": "berlin|paris", "Europe/Warsaw": "berlin|paris", "Europe/Copenhagen": "berlin|paris", "Europe/Stockholm": "berlin|paris", "Europe/Oslo": "berlin|paris",
    "America/New_York": "new_york", "America/Detroit": "new_york", "America/Chicago": "new_york", "America/Toronto": "toronto|new_york", "America/Montreal": "toronto|new_york",
    "America/Los_Angeles": "los_angeles", "America/Vancouver": "los_angeles", "America/Phoenix": "los_angeles", "America/Denver": "los_angeles",
    "America/Mexico_City": "mexico_city", "America/Sao_Paulo": "sao_paulo", "America/Argentina/Buenos_Aires": "buenos_aires|sao_paulo", "America/Montevideo": "buenos_aires|sao_paulo",
    "Asia/Tokyo": "tokyo", "Asia/Seoul": "seoul|tokyo", "Asia/Singapore": "singapore", "Asia/Kuala_Lumpur": "singapore", "Asia/Bangkok": "bangkok|singapore", "Asia/Dubai": "dubai|new_delhi", "Asia/Muscat": "dubai|new_delhi", "Asia/Riyadh": "dubai|new_delhi", "Asia/Qatar": "dubai|new_delhi",
    "Asia/Kolkata": "new_delhi", "Asia/Calcutta": "new_delhi", "Australia/Sydney": "sydney", "Australia/Melbourne": "sydney", "Australia/Brisbane": "sydney",
    "Africa/Cairo": "cairo", "Africa/Johannesburg": "cape_town", "Africa/Lagos": "lagos|cape_town", "Africa/Accra": "lagos|cape_town", "Africa/Nairobi": "nairobi", "Asia/Jakarta": "jakarta|singapore", "Europe/Istanbul": "istanbul|cairo", "Europe/Athens": "istanbul|berlin", "Asia/Pontianak": "jakarta|singapore", "Asia/Makassar": "jakarta|singapore", "Africa/Addis_Ababa": "nairobi", "Africa/Kampala": "nairobi", "Africa/Dar_es_Salaam": "nairobi",
  };

  // Every city with a temperature or rain call this week, from the plain calls the Track record keeps.
  function cities(D) {
    const T = D.tally || {}, out = new Map();
    for (const c of T.now || []) {
      const m = /^(weather|rain)_(.+)$/.exec(c.id);
      if (!m || !(c.kind === "temp" || c.kind === "rain") || /^world_|arctic/.test(m[2])) continue;  // the world's air, the oceans and sea ice are not cities
      const key = m[2], it = out.get(key) || { key, name: c.name };
      it[c.kind] = c; out.set(key, it);
    }
    return [...out.values()].sort((a, b) => a.name.localeCompare(b.name));
  }

  // The settled calls for one series, newest first, from the day-by-day record.
  function past(D, id, n = 8) {
    const rows = [];
    for (const d of (D.tally || {}).days || []) for (const c of d.calls) if (c[0] === id) rows.push({ date: d.date, right: !!c[4], said: c[2], was: c[8] });
    return rows.sort((a, b) => (a.date < b.date ? 1 : -1)).slice(0, n);
  }

  function pick(list) {
    const kept = read();
    if (kept && list.some((c) => c.key === kept)) return kept;
    let zone = "";
    try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) { /* old browser */ }
    const guess = (ZONES[zone] || "").split("|").find((k) => list.some((c) => c.key === k));
    return guess || (list[0] || {}).key;
  }

  // The last six weeks of daily highs and the range it gives for the target day, as one small chart.
  function chart(D, c, w = 600, h = 150) {
    const o = (D.outlook || []).find((x) => x.id === c.id);
    const pts = ((o && o.history) || []).slice(-42).filter(([, v]) => isFinite(v));
    if (pts.length < 5) return "";
    const t = (s) => Date.parse(String(s).slice(0, 10) + "T12:00:00Z");
    const t0 = t(pts[0][0]), t1 = Math.max(t(c.target), t(pts[pts.length - 1][0]) + 864e5);
    const vals = pts.map(([, v]) => v).concat([c.lo, c.hi].filter(isFinite));
    const lo = Math.min(...vals) - 1, hi = Math.max(...vals) + 1;
    const X = (v) => (10 + ((v - t0) / (t1 - t0)) * (w - 30)).toFixed(1), Y = (v) => (h - 20 - ((v - lo) / (hi - lo)) * (h - 32)).toFixed(1);
    const line = pts.map(([d, v], i) => `${i ? "L" : "M"}${X(t(d))} ${Y(v)}`).join("");
    const last = pts[pts.length - 1], tx = X(t(c.target));
    const band = isFinite(c.lo) && isFinite(c.hi) ? `<rect class="cy-band" x="${(+tx - 7).toFixed(1)}" width="14" y="${Y(c.hi)}" height="${Math.max(2, Y(c.lo) - Y(c.hi)).toFixed(1)}" rx="4"><title>Likely ${c.lo.toFixed(0)} to ${c.hi.toFixed(0)} °C on ${esc(day(c.target))}</title></rect>` : "";
    return `<svg class="cy-chart" viewBox="0 0 ${w} ${h}" role="img" aria-label="Daily highs in ${esc(c.name)} for six weeks, ${last[1].toFixed(0)} °C on the newest day; likely ${c.lo.toFixed(0)} to ${c.hi.toFixed(0)} °C on ${esc(day(c.target))}">
      <path d="${line}"/><circle cx="${X(t(last[0]))}" cy="${Y(last[1])}" r="3.5"/>${band}
      <text class="lab" x="10" y="${h - 5}">${esc(day(pts[0][0]))}</text><text class="lab" x="${X(t(last[0]))}" y="${Math.max(12, Y(last[1]) - 9)}" text-anchor="end">${last[1].toFixed(0)}°</text><text class="lab" x="${w - 8}" y="${h - 5}" text-anchor="end">${esc(day(c.target))}</text></svg>`;
  }

  // How far to trust the call: its own record in this city, said plainly, including when it is poor.
  function trust(rec, what) {
    if (!rec || !rec.n) return `<p class="cy-trust">No ${what} calls here have settled yet, so there is no record to go on.</p>`;
    const s = rec.right / rec.n, tone = rec.n < 5 ? "few" : s >= 0.7 ? "good" : s >= 0.5 ? "mid" : "bad";
    const say = tone === "few" ? `Only ${rec.n} settled so far, too few to judge.` : tone === "good" ? "It has mostly been right here." : tone === "mid" ? "A little better than a coin toss here." : "It has been wrong more often than right here lately, so take this one lightly.";
    return `<p class="cy-trust ${tone}"><b>${rec.right} of ${rec.n}</b> ${what} calls right in ${esc(rec.city)} (${pct(s)}). ${say}</p>`;
  }

  function strip(rows) {
    if (!rows.length) return "";
    return `<ol class="cy-past" aria-label="Recent calls, newest first">${rows.map((r) => `<li class="${r.right ? "ok" : "no"}" title="${esc(day(r.date))}: said ${esc(r.said.toLowerCase())}; it was ${esc(r.was)}">${r.right ? "✓" : "✗"}</li>`).join("")}</ol>`;
  }

  function body(D, list, key) {
    const c = list.find((x) => x.key === key) || list[0];
    const t = c.temp, r = c.rain;
    const tempHtml = t ? `<div class="cy-part"><span class="cy-k">Next week · ${esc(day(t.target))}</span>
        <p class="cy-call ${t.up ? "up" : "down"}">${t.up ? "▲" : "▼"} ${esc(t.call)}</p>
        <p class="cy-range">Daily high likely <b>${t.lo.toFixed(0)}–${t.hi.toFixed(0)} °C</b> · <span class="cy-ch">${pct(t.chance)} sure</span></p>
        ${window.WPThree ? window.WPThree.bar({ ...t, name: c.name }) : ""}
        ${chart(D, t)}${trust(t.record && { ...t.record, city: c.name }, "temperature")}${strip(past(D, t.id))}</div>` : "";
    const wet = r && r.up;
    const rainHtml = r ? `<div class="cy-part"><span class="cy-k">Rain · ${esc(day(r.target))}</span>
        <p class="cy-call rain ${wet ? "wet" : "dry"}"><span aria-hidden="true">${wet ? "☂" : "☀"}</span> ${esc(r.call)}</p>
        <p class="cy-range"><span class="cy-ch">${pct(r.chance)} sure</span>${isFinite(r.hi) ? ` · up to about <b>${Math.max(0, r.hi).toFixed(0)} mm</b> at most` : ""}</p>
        ${r.target < r.made_on ? `<p class="cy-lag">The weather archive runs a couple of days behind, so this is the call for the first day it does not have yet; it settles when that day arrives.</p>` : ""}
        ${trust(r.record && { ...r.record, city: c.name }, "rain")}${strip(past(D, r.id))}</div>` : "";
    return `<div class="cy-pick" role="group" aria-label="Choose a city">${list.map((x) => `<button class="chip${x.key === c.key ? " on" : ""}" data-city="${esc(x.key)}" aria-pressed="${x.key === c.key}">${esc(x.name)}</button>`).join("")}</div>
      <div class="cy-grid">${tempHtml}${rainHtml}</div>
      <p class="cy-note">Made on ${esc(day((t || r).made_on))} by TimesFM from ${esc(c.name)}'s own weather history (Open-Meteo). It is a statistical call, not a weather service's forecast, and every call here is scored against what really happened.</p>`;
  }

  function card(D) {
    const list = cities(D);
    if (!list.length) return "";
    return `<section class="block cy" id="your-city" aria-labelledby="cy-h"><header class="bh"><div><h2 id="cy-h">Your city</h2>
      <p>Warmer or cooler next week, and will it rain, with how often it has been right there.</p></div></header>
      <div class="cy-body" data-city-body>${body(D, list, pick(list))}</div></section>`;
  }

  // Changing city redraws this card only, and remembers the choice.
  function wire(host, D) {
    const box = host.querySelector("[data-city-body]");
    if (!box) return;
    const row = box.querySelector(".cy-pick"), on = box.querySelector(".cy-pick [aria-pressed=true]");
    if (row && on && row.scrollWidth > row.clientWidth) row.scrollLeft = Math.max(0, on.offsetLeft - row.offsetLeft - 8);
    box.addEventListener("click", (e) => {
      const b = e.target.closest("[data-city]");
      if (!b) return;
      e.stopPropagation();
      write(b.dataset.city);
      box.innerHTML = body(D, cities(D), b.dataset.city);
      const on = box.querySelector(`[data-city="${CSS.escape(b.dataset.city)}"]`);
      if (on) { on.focus({ preventScroll: true }); on.scrollIntoView({ block: "nearest", inline: "nearest" }); }
    });
  }

  window.WPCity = { card, wire, cities, pick, past };
})();
