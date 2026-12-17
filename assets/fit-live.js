/* fit-live.js - the module fit bench for learn-data-product-owner-with-phoebe
 *
 * Everything here is CONSTRUCTED: Lanternworks, its 12 current clients, its 6 next clients, their
 * needs and every cost. What is COMPUTED LIVE is the consequence of the learner's ten choices:
 * who is served without custom code, build and upkeep weeks, setting combinations, test nights and
 * the median weeks to go live. materials/fit_reference.py is an independent Python reference.
 *
 * Page API: MFB.evaluate(design, yes, same), MFB.setRung(id), MFB.setChoice(need, choice), MFB.state()
 */
(function (root) {
  "use strict";
  var D = {"needs":[{"id":"login","label":"How people sign in","default":"single sign-on"},{"id":"region","label":"Where data must stay","default":"Singapore"},{"id":"language","label":"Screen language","default":"English"},{"id":"source","label":"Where the data comes from","default":"cloud warehouse"},{"id":"channel","label":"Where alerts go","default":"team chat"},{"id":"roles","label":"Who may do what","default":"three standard roles"},{"id":"approval","label":"Sign-off before an alert goes live","default":"one approver"},{"id":"retention","label":"How long history is kept","default":"1 year"},{"id":"branding","label":"Client's own look","default":"logo and colour"},{"id":"logic","label":"What counts as unusual","default":"fixed limit"}],"known":[{"id":"Grocer","worth":60,"v":{"login":"email and password","region":"Singapore","language":"English","source":"cloud warehouse","channel":"team chat","roles":"three standard roles","approval":"none","retention":"1 year","branding":"none","logic":"percent change"}},{"id":"Bank","worth":240,"v":{"login":"single sign-on","region":"Singapore","language":"English","source":"operational database","channel":"team chat","roles":"custom roles","approval":"two approvers","retention":"7 years","branding":"full custom theme","logic":"client's own model"}},{"id":"Clinic group","worth":70,"v":{"login":"single sign-on","region":"Singapore","language":"English","source":"operational database","channel":"email","roles":"three standard roles","approval":"one approver","retention":"7 years","branding":"none","logic":"fixed limit"}},{"id":"Haulier","worth":45,"v":{"login":"email and password","region":"Singapore","language":"English","source":"ERP files","channel":"text message","roles":"three standard roles","approval":"none","retention":"90 days","branding":"none","logic":"fixed limit"}},{"id":"Hotel chain","worth":65,"v":{"login":"single sign-on","region":"EU","language":"English","source":"cloud warehouse","channel":"email","roles":"three standard roles","approval":"none","retention":"1 year","branding":"none","logic":"seasonal pattern"}},{"id":"Fashion retailer","worth":55,"v":{"login":"email and password","region":"EU","language":"English","source":"cloud warehouse","channel":"team chat","roles":"three standard roles","approval":"none","retention":"1 year","branding":"logo and colour","logic":"percent change"}},{"id":"Energy firm","worth":90,"v":{"login":"single sign-on","region":"Australia","language":"English","source":"event stream","channel":"webhook","roles":"three standard roles","approval":"one approver","retention":"1 year","branding":"none","logic":"seasonal pattern"}},{"id":"Insurer","worth":110,"v":{"login":"single sign-on","region":"EU","language":"English","source":"lakehouse","channel":"email","roles":"custom roles","approval":"one approver","retention":"7 years","branding":"none","logic":"percent change"}},{"id":"Telecom","worth":95,"v":{"login":"single sign-on","region":"Singapore","language":"Thai","source":"lakehouse","channel":"webhook","roles":"three standard roles","approval":"one approver","retention":"90 days","branding":"none","logic":"seasonal pattern"}},{"id":"School network","worth":30,"v":{"login":"email and password","region":"Australia","language":"English","source":"spreadsheets","channel":"email","roles":"three standard roles","approval":"none","retention":"1 year","branding":"none","logic":"fixed limit"}},{"id":"Airline","worth":100,"v":{"login":"single sign-on","region":"US","language":"English","source":"cloud warehouse","channel":"team chat","roles":"three standard roles","approval":"none","retention":"90 days","branding":"none","logic":"percent change"}},{"id":"Manufacturer","worth":80,"v":{"login":"single sign-on","region":"US","language":"English","source":"ERP files","channel":"team chat","roles":"three standard roles","approval":"none","retention":"1 year","branding":"none","logic":"fixed limit"}}],"next":[{"id":"Pharmacy chain","v":{"login":"single sign-on","region":"Singapore","language":"English","source":"cloud warehouse","channel":"team chat","roles":"three standard roles","approval":"one approver","retention":"1 year","branding":"none","logic":"percent change"}},{"id":"Property firm","v":{"login":"email and password","region":"Singapore","language":"English","source":"CRM export","channel":"email","roles":"three standard roles","approval":"none","retention":"90 days","branding":"none","logic":"fixed limit"}},{"id":"Port operator","v":{"login":"single sign-on","region":"EU","language":"English","source":"sensor feed","channel":"team chat","roles":"three standard roles","approval":"none","retention":"1 year","branding":"none","logic":"seasonal pattern"}},{"id":"Food delivery","v":{"login":"single sign-on","region":"US","language":"English","source":"event stream","channel":"on-call pager","roles":"three standard roles","approval":"none","retention":"90 days","branding":"none","logic":"percent change"}},{"id":"University","v":{"login":"single sign-on","region":"Australia","language":"English","source":"lakehouse","channel":"email","roles":"three standard roles","approval":"none","retention":"1 year","branding":"none","logic":"fixed limit"}},{"id":"Public agency","v":{"login":"smart card","region":"Singapore","language":"English","source":"mainframe extract","channel":"email","roles":"custom roles","approval":"two approvers","retention":"7 years","branding":"none","logic":"fixed limit"}}],"costs":{"base_build":6,"base_upkeep":2,"fixed_build":1,"fixed_upkeep":0.25,"setting_build":1,"setting_build_per_value":0.75,"setting_upkeep_per_value":0.25,"addon_build":5,"addon_upkeep":1.5,"branch_build":3,"branch_upkeep":2,"base_live":1,"addon_live":3,"branch_live":4,"nightly":1200,"cap_build":34,"cap_upkeep":9,"cap_live":4},"rungs":[{"id":"r0","name":"Everything fixed","design":{"login":"fixed","region":"fixed","language":"fixed","source":"fixed","channel":"fixed","roles":"fixed","approval":"fixed","retention":"fixed","branding":"fixed","logic":"fixed"}},{"id":"r1","name":"Yes to everyone, in custom code","design":{"login":"fixed","region":"fixed","language":"fixed","source":"fixed","channel":"fixed","roles":"fixed","approval":"fixed","retention":"fixed","branding":"fixed","logic":"fixed"},"yes":true},{"id":"r2","name":"Everything is a setting","design":{"login":"setting","region":"setting","language":"setting","source":"setting","channel":"setting","roles":"setting","approval":"setting","retention":"setting","branding":"setting","logic":"setting"}},{"id":"r3","name":"Everything is an add-on","design":{"login":"addon","region":"addon","language":"addon","source":"addon","channel":"addon","roles":"addon","approval":"addon","retention":"addon","branding":"addon","logic":"addon"}},{"id":"r4","name":"Sorted need by need","design":{"login":"setting","region":"setting","language":"fixed","source":"addon","channel":"setting","roles":"fixed","approval":"setting","retention":"setting","branding":"decline","logic":"setting"}}]};
  var CH = ["fixed", "setting", "addon", "decline"];
  var NAME = { fixed: "Fixed", setting: "Setting", addon: "Add-on", decline: "Decline" };

  function seen(k, clients) {
    var s = {};
    clients.forEach(function (c) { if (c.v[k] !== "none") s[c.v[k]] = 1; });
    return Object.keys(s);
  }
  function median(a) {
    if (!a.length) return null;
    var b = a.slice().sort(function (x, y) { return x - y; }), m = b.length >> 1;
    return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2;
  }
  function r2(x) { return Math.round(x * 100) / 100; }

  function evaluate(design, yes, same) {
    var C = D.costs, def = {};
    D.needs.forEach(function (n) { def[n.id] = n.default; });
    function swap(c) { return same ? { id: c.id, worth: c.worth, v: def } : c; }
    var known = D.known.map(swap), next = D.next.map(swap);
    var build = C.base_build, upkeep = C.base_upkeep, combos = 1;
    D.needs.forEach(function (n) {
      var d = design[n.id], vals = seen(n.id, known).length;
      var off = known.some(function (c) { return c.v[n.id] === "none"; }) ? 1 : 0;
      if (d === "fixed") { build += C.fixed_build; upkeep += C.fixed_upkeep; }
      else if (d === "setting") {
        build += C.setting_build + C.setting_build_per_value * vals;
        upkeep += C.setting_upkeep_per_value * vals;
        combos *= vals + off;
      } else if (d === "addon") { build += C.addon_build; upkeep += C.addon_upkeep; }
    });
    var out = { known: 0, next: 0, worth: 0, branches: 0, missing: {} }, lives = [];
    function run(c, isKnown) {
      var gaps = [], live = C.base_live;
      D.needs.forEach(function (n) {
        var d = design[n.id], v = c.v[n.id];
        if (v === "none") return;
        if (d === "fixed" && v === n.default) return;
        if (d === "setting" && seen(n.id, known).indexOf(v) >= 0) return;
        if (d === "addon") { live += C.addon_live; return; }
        gaps.push(n.id);
      });
      if (gaps.length) out.missing[c.id] = gaps;
      if (!gaps.length) {
        out[isKnown ? "known" : "next"] += 1;
        if (isKnown) { out.worth += c.worth; lives.push(live); }
      } else if (yes && isKnown) {
        out.branches += gaps.length;
        build += C.branch_build * gaps.length;
        upkeep += C.branch_upkeep * gaps.length;
        lives.push(live + C.branch_live * gaps.length);
      }
    }
    known.forEach(function (c) { run(c, true); });
    next.forEach(function (c) { run(c, false); });
    out.build = r2(build); out.upkeep = r2(upkeep); out.combos = combos;
    out.nights = Math.ceil(combos / C.nightly); out.live = median(lives);
    out.fits = out.build <= C.cap_build && out.upkeep <= C.cap_upkeep && out.nights <= 1 && out.live !== null && out.live <= C.cap_live;
    return out;
  }

  var api = { data: D, evaluate: evaluate };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
  root.MFB = api;

  var host = document.getElementById("mfb-bench");
  if (!host) return;
  var LBL = {}; D.needs.forEach(function (n) { LBL[n.id] = n.label; });
  var st = { rung: "r0", design: copy(D.rungs[0].design), yes: false, same: false };
  function copy(o) { return JSON.parse(JSON.stringify(o)); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;"); }
  function num(x) { return x.toLocaleString("en-US"); }
  function tally(k) {
    var t = {}; D.known.forEach(function (c) { t[c.v[k]] = (t[c.v[k]] || 0) + 1; });
    return Object.keys(t).sort(function (a, b) { return t[b] - t[a]; }).map(function (v) {
      return esc(v === "none" ? "no need" : v) + " " + t[v];
    }).join(" · ");
  }
  function metric(l, v, u, over) {
    return '<div class="mfb-metric' + (over ? " is-over" : "") + '"><span class="mfb-mlabel">' + l + '</span><span class="mfb-mvalue">' + v +
      '</span><span class="mfb-munit">' + u + (over ? ' <b class="mfb-tag is-bad">over the limit</b>' : "") + "</span></div>";
  }
  function verdict(e) {
    var C = D.costs, over = [];
    function list(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }
    if (e.build > C.cap_build) over.push("build weeks");
    if (e.upkeep > C.cap_upkeep) over.push("upkeep");
    if (e.nights > 1) over.push("test nights");
    if (e.live !== null && e.live > C.cap_live) over.push("time to go live");
    if (st.same) return ["is-ok", "Check mode: every client now has identical needs. Any design that declines nothing serves all 18, so the variety between clients is what the exercise measures. Decline something everyone needs and nobody is served."];
    if (e.branches) return ["is-bad", "All 12 clients said yes to, by writing " + e.branches + " pieces of one-client code. Over the limit on " + list(over) + ". Served by the shared module itself: " + e.known + " of 12."];
    if (over.length) return ["is-bad", "Serves " + e.known + " of 12 today and " + e.next + " of the next 6, but is over the limit on " + list(over) + "."];
    if (!e.known) return ["is-bad", "Inside every limit, and serves nobody. A module that is easy to run and fits no client is not a product."];
    if (e.known >= 9) return ["is-good", "Inside every limit, serving " + e.known + " of 12 today and " + e.next + " of the next 6. Nine is the most any design can reach inside these limits."];
    return ["is-ok", "Inside every limit, serving " + e.known + " of 12 today and " + e.next + " of the next 6. " + (e.known === 8 ? "One more client is reachable. Look at the needs you made flexible for very few clients." : "More clients are reachable.")];
  }
  function draw() {
    var C = D.costs, e = evaluate(st.design, st.yes, st.same), v = verdict(e), h = "";
    h += '<div class="mfb-panel"><h3 class="mfb-title">Smart alerts: ten needs, four answers</h3><p class="mfb-intro">Start from a ready-made design, then change any row. Lanternworks, its clients and all costs are constructed. Every result is computed from your choices.</p>';
    h += '<div class="mfb-row"><span class="mfb-rlabel">Start from</span>' + D.rungs.map(function (r) {
      return '<button type="button" class="mfb-chip' + (st.rung === r.id ? " is-on" : "") + '" aria-pressed="' + (st.rung === r.id) + '" data-rung="' + r.id + '">' + esc(r.name) + "</button>"; }).join("") + "</div>";
    h += '<p class="mfb-verdict ' + v[0] + '" role="status" aria-live="polite">' + v[1] + "</p>";
    h += '<div class="mfb-metrics">' +
      metric("Clients served today", e.known + " of 12", "with the shared module, no custom code") +
      metric("Next clients served", e.next + " of 6", "clients you had not met when you chose") +
      metric("Build", num(e.build) + " weeks", "limit " + C.cap_build, e.build > C.cap_build) +
      metric("Upkeep", num(e.upkeep) + " weeks a year", "limit " + C.cap_upkeep, e.upkeep > C.cap_upkeep) +
      metric("Setting combinations", num(e.combos), num(e.nights) + (e.nights === 1 ? " night" : " nights") + " to test them all, limit 1", e.nights > 1) +
      metric("Time to go live", e.live === null ? "no client" : num(e.live) + (e.live === 1 ? " week" : " weeks"), "median client, limit " + C.cap_live, e.live !== null && e.live > C.cap_live) + "</div>";
    h += '<div class="mfb-block"><p class="mfb-bh">Your ten choices</p>' + D.needs.map(function (n) {
      return '<div class="mfb-need"><div class="mfb-nh"><b>' + esc(n.label) + '</b><span>Today: ' + tally(n.id) + '</span><span>If fixed: ' + esc(n.default) + '</span></div><div class="mfb-opts" role="group" aria-label="' + esc(n.label) + '">' +
        CH.map(function (c) { var on = st.design[n.id] === c; return '<button type="button" class="mfb-chip' + (on ? " is-on" : "") + '" aria-pressed="' + on + '" data-need="' + n.id + '" data-c="' + c + '">' + NAME[c] + "</button>"; }).join("") + "</div></div>"; }).join("") + "</div>";
    var miss = D.known.concat(D.next).filter(function (c) { return e.missing[c.id]; });
    h += '<div class="mfb-block"><p class="mfb-bh">Who the shared module does not fit, and why</p>' + (miss.length ? '<ul class="mfb-hits">' + miss.map(function (c) {
      return "<li><b>" + esc(c.id) + "</b>" + (c.worth ? " (" + c.worth + "k a year)" : " (next client)") + ": " + e.missing[c.id].map(function (k) { return LBL[k].toLowerCase(); }).join(", ") + "</li>"; }).join("") + "</ul>" : '<p class="mfb-none">Everyone fits.</p>') + "</div>";
    h += '<button type="button" class="mfb-break' + (st.same ? " is-on" : "") + '" aria-pressed="' + st.same + '" data-same="1">Check the exercise: give every client the same needs</button>';
    h += '<p class="mfb-hint">Constructed costs: fixed 1 build week; setting 1 week plus 0.75 per value; add-on 5 weeks, and 3 extra weeks for each client who connects one; one-client code 3 weeks to build, 2 weeks a year to keep. A setting lists only the values today\u2019s clients use. The nightly run tests 1,200 combinations.</p></div>';
    host.innerHTML = h;
  }
  function setRung(id) {
    var r = D.rungs.filter(function (x) { return x.id === id; })[0]; if (!r) return;
    st.rung = id; st.design = copy(r.design); st.yes = !!r.yes; st.same = false; draw();
  }
  function setChoice(k, c) { st.design[k] = c; st.yes = false; st.rung = null; draw(); }
  host.addEventListener("click", function (ev) {
    var b = ev.target.closest("button"); if (!b) return;
    var key = b.dataset.rung ? '[data-rung="' + b.dataset.rung + '"]' : b.dataset.need ? '[data-need="' + b.dataset.need + '"][data-c="' + b.dataset.c + '"]' : "[data-same]";
    if (b.dataset.rung) setRung(b.dataset.rung);
    else if (b.dataset.need) setChoice(b.dataset.need, b.dataset.c);
    else if (b.dataset.same) { st.same = !st.same; draw(); }
    var f = host.querySelector(key); if (f) f.focus({ preventScroll: true });
  });
  api.setRung = setRung; api.setChoice = setChoice; api.state = function () { return { state: copy(st), result: evaluate(st.design, st.yes, st.same) }; };
  draw();
})(typeof window !== "undefined" ? window : this);
