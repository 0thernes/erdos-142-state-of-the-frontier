"use strict";
const $ = (id) => document.getElementById(id),
  data = JSON.parse($("payload").textContent),
  el = (tag, txt, cls) => {
    let x = document.createElement(tag);
    if (txt != null) x.textContent = txt;
    if (cls) x.className = cls;
    return x;
  };
function a(txt, url) {
  let x = el("a", txt);
  if (
    /^https:\/\//.test(url) ||
    url === "Report.html#ch7" ||
    url === "finite-check/evidence.json" ||
    /^receipts\/[\w.\-]+$/.test(url)
  ) {
    x.href = url;
    x.target = "_blank";
    x.rel = "noopener noreferrer";
  }
  return x;
}
const fmt = (n) => n.toLocaleString("en-US");
let sample = 70,
  highlight = -1;
let currentArea = "Finite comparisons",
  selection = "F17";
const fieldRecords = data.comparisons;
const areaButtons = new Map();
function showArea(area, selected) {
  currentArea = area;
  for (const [name, button] of areaButtons)
    button.setAttribute("aria-pressed", name === area);
  const options = fieldRecords.filter((r) => r.kind === area);
  const list = $("people");
  list.replaceChildren();
  for (const item of options) list.add(new Option(item.title, item.id));
  list.value = options.some((r) => r.id === selected)
    ? selected
    : options[0].id;
  showContribution();
}
function sourceLink(url, position, record) {
  const destination = new URL(url);
  const host = destination.hostname.replace(/^www\./, "");
  const path = destination.pathname.split("/");
  const label = host === "github.com" && path[1]
      ? path[1] + " · " + (path[3] === "issues" ? "discussion" : path.at(-1))
      : host;
  const link = a(position + 1 + " · " + label + " ↗", url);
  link.title = url;
  link.setAttribute("aria-label", link.textContent + " · " + record.title);
  return link;
}
function showContribution() {
  const list = $("people"),
    idx = list.selectedIndex,
    record = fieldRecords.find((r) => r.id === list.value);
  selection = record.id;
  $("position").textContent = idx + 1 + " of " + list.length;
  $("fieldBack").disabled = idx === 0;
  $("fieldNext").disabled = idx === list.length - 1;
  const sources = el("div", null, "evidence");
  for (const [i, ref] of record.sources.entries())
    sources.append(sourceLink(ref, i, record));
  const details = el("button", "Inspect " + record.id + " in the evidence");
  details.onclick = () => {
    choose("comparisons", record.id);
    $("explore").scrollIntoView();
  };
  $("account").replaceChildren(
    el("div", record.status + "  /  " + record.date, "meta"),
    el("h3", record.title),
    el("p", record.summary),
    el("p", record.scope, "scope"),
    sources,
    details,
  );
}
for (const name of [
  "Finite comparisons",
  "Interval upper bounds",
  "Constructions",
  "Formalization & status",
  "Counting",
]) {
  const b = el("button", name);
  areaButtons.set(name, b);
  $("areas").append(b);
  b.onclick = () => showArea(name);
}
$("people").onchange = showContribution;
for (const [id, step] of [
  ["fieldBack", -1],
  ["fieldNext", 1],
])
  $(id).onclick = () => {
    $("people").selectedIndex += step;
    showContribution();
  };
showArea(currentArea, selection);
function points() {
  const masks =
    sample === 70
      ? [4415744, 32209826, 16686040, 12450520, 32209826]
      : [106197, 112071, 16985808, 131076, 1215250];
  const on = (i) => (masks[Math.floor(i / 25)] >> i % 25) & 1;
  let lines = new Map();
  for (let i = 0; i < 125; i++)
    for (let j = i + 1; j < 125; j++) {
      let indexes = Array.from({ length: 5 }, (_, t) =>
        [1, 5, 25].reduce((v, p) => {
          let xi = Math.floor(i / p) % 5,
            xj = Math.floor(j / p) % 5;
          return v + p * ((xi + (xj - xi) * t + 20) % 5);
        }, 0),
      ).sort((a, b) => a - b);
      lines.set(indexes.join(","), indexes);
    }
  let ranked = [...lines.values()]
    .map((L) => [L, L.reduce((s, p) => s + on(p), 0)])
    .sort((x, y) => y[1] - x[1]);
  let across = ranked.filter(
    ([l]) => new Set(l.map((i) => Math.floor(i / 25))).size === 5,
  );
  const chosen = highlight < 0 ? [] : across[highlight % across.length][0];
  $("planes").setAttribute(
    "aria-label",
    sample +
      " selected points. " +
      (chosen.length
        ? "Selected line through " +
          chosen
            .map(
              (i) =>
                "(" +
                [i % 5, Math.floor(i / 5) % 5, Math.floor(i / 25)].join(", ") +
                ") " +
                (on(i) ? "occupied" : "omitted"),
            )
            .join(", ")
        : "All " + lines.size + " lines checked."),
  );
  $("planes").replaceChildren();
  $("planeLabels").replaceChildren();
  for (let z = 0; z < 5; z++) {
    const p = el("div", null, "plane");
    let n = 0;
    for (let i = z * 25; i < z * 25 + 25; i++) {
      let b = el(
        "span",
        null,
        "dot" + (on(i) ? " on" : "") + (chosen.includes(i) ? " marked" : ""),
      );
      b.title =
        "(" +
        [i % 5, Math.floor(i / 5) % 5, z].join(", ") +
        ") " +
        (on(i) ? "selected" : "omitted");
      if (chosen.includes(i) && !on(i))
        ((b.style.background = "transparent"),
          (b.style.boxShadow = "0 0 0 2px #ffb381"));
      p.append(b);
      n += on(i);
    }
    $("planes").append(p);
    $("planeLabels").append(el("span", "z" + z + " · " + n));
  }
  $("ptTitle").textContent =
    sample + " points, at most " + ranked[0][1] + " per line";
  $("ptInfo").textContent = chosen.length
    ? "Orange line " +
      ((highlight % across.length) + 1) +
      " · " +
      chosen.reduce((s, i) => s + on(i), 0) +
      " of 5 occupied. Outlines mark omitted sites."
    : fmt(lines.size) +
      " distinct lines tested here. Filled dots mark the selected sites.";
  $("ex70").setAttribute("aria-pressed", sample === 70);
  $("ex42").setAttribute("aria-pressed", sample === 42);
  $("showLine").textContent = chosen.length ? "Next line" : "Highlight a line";
}
for (let n of [42, 70])
  $("ex" + n).onclick = () => {
    sample = n;
    highlight = -1;
    points();
  };
$("showLine").onclick = () => {
  highlight++;
  points();
};
points();
const metrics = [
  [
    "Line-free maximum · AG(3,5)",
    "Upper bound in recent preprint",
    72,
    70,
    "Proposed exclusion of 71 and 72",
    "The lower example of 70 was known. Two project searches excluded a 54-point blocker under a shared reduction.",
    "A computer-assisted upper claim. The shared reduction is still a dependency.",
    21,
  ],
  [
    "Three terms · closest two-state refinement",
    "Deldor14",
    2.505367166896817,
    2.50536707965507,
    "0.000003482% smaller coefficient",
    "The displacement and witness are shared. Further changes to this fixed volume have very little room.",
    "The analytic and integer transfers need separate review.",
    9,
  ],
  [
    "Three terms · constants catalogue",
    "Kawane",
    2.5856858564,
    2.50536707966,
    "3.106% smaller coefficient",
    "These are different families. Deldor14 and Pokulevskii supplied much of the underlying gain.",
    "The catalogue is not a complete record of ongoing work.",
    9,
  ],
  [
    "Five terms · first project estimate",
    "P11",
    5.51744584,
    5.41959692926,
    "1.773% smaller coefficient",
    "Both bounds use the cube root of log₂ N. The new two-band alphabet retains 3/5.",
    "Lean checks the finite inequality. The asymptotic optimization uses the manuscript.",
    11,
  ],
  [
    "Five terms · external coefficient",
    "O’Bryant",
    6,
    5.41959692926,
    "9.673% smaller coefficient",
    "Hunter also announced a saving. A numerical comparison with the explicit older coefficient does not establish priority.",
    "The exponent stays at one third.",
    11,
  ],
  [
    "Ternary cap growth · listed endpoint",
    "Linge",
    2.2296496059,
    2.22965686417,
    "0.0003255% larger lower endpoint",
    "The walk arithmetic passed. The claimed growth uses Lu’s filling argument.",
    "The ambient spaces are powers of the three-element field.",
    10,
  ],
  [
    "Round three · width of the bracket",
    "December 8 plan",
    "0.00857449…",
    "0.00097218…",
    "About 89% narrower",
    "The proposed 8/21 is too small for intervals. The new bracket is [952/2475, 7776/20165].",
    "The limiting optimum is still unknown.",
    14,
  ],
  [
    "29-cycle · fourth-power code",
    "Codenotti, Gerace & Resta",
    "42,017",
    "42,050",
    "33 additional words",
    "A fresh check inspected all 3,364,000 directed neighbors of the project code.",
    "This supports a lower bound on capacity. The comparator is the 2003 table.",
    0,
  ],
];
metrics.forEach((m, i) => $("metric").add(new Option(m[0], i)));
function compare() {
  const [title, old, u, v, diff, desc, limit, id] = metrics[+$("metric").value],
    div = $("comparison"),
    pair = el("div", null, "pair");
  for (const [name, value] of [
    [old, u],
    ["0thernes", v],
  ]) {
    let item = el("div");
    item.append(el("small", name), el("b", value));
    pair.append(item);
  }
  div.replaceChildren(
    pair,
    el("p", diff, "score"),
    el("p", desc),
    el("p", limit, "muted"),
  );
  const b = el("button", id ? "View item " + id : "View archive R5");
  b.onclick = () => {
    choose(id ? "roadmap" : "portfolio", id ? String(id) : "R5");
    $("explore").scrollIntoView();
  };
  div.append(b);
}
$("metric").onchange = compare;
compare();
for (let k = 3; k <= 10; k++) $("k").add(new Option(k, k));
$("k").value = "6";
function cut() {
  let items = data.cutoffs.filter((x) => x.k === +$("k").value);
  $("D").max = items.length;
  let d = +$("D").value,
    r = items[d - 1];
  $("dval").textContent = d;
  $("cutplot").replaceChildren();
  for (const v of items) {
    let b = el(
      "div",
      null,
      "bar" + (v.D === d ? " selected" : v.method !== "Prefix" ? " un" : ""),
    );
    let [n, t] = v.density.split("/").map(Number);
    b.style.height = (100 * n) / t + "%";
    b.title = v.D + " → " + v.density;
    $("cutplot").append(b);
  }
  $("cuttext").textContent =
    "β = " +
    r.density +
    " · " +
    r.status +
    " · " +
    r.method +
    " · witness length " +
    r.period;
  $("word").textContent = r.word;
  $("cutlink").href = r.url;
}
$("k").onchange = cut;
$("D").oninput = cut;
cut();
const names = {
  roadmap: "28 decisions",
  comparisons: "Outside comparisons",
  publicmap: "GitHub index",
  tiers: "Repository review",
  corrections: "Historical review",
  ratios: "Doubling ratios",
  inputs: "Reading register",
  studies: "Study directories",
  cutoffs: "Cutoff values",
  bounds: "Bound register",
  findings: "Findings",
  papers: "PDF index",
  subproblems: "Subproblems",
  claims: "Legacy claims",
  gaps: "Legacy gaps",
  conflicts: "Legacy conflicts",
  replays: "Fresh replays",
  issues: "GitHub issues",
  runs: "Source CI runs",
  portfolio: "Research ledger",
  repos: "Public projects",
  math: "Math problems",
  mega: "Mega Atlas",
  paths: "All source paths",
  zenodo: "Zenodo checks",
};
const notes = {
  publicmap:
    "31 public records screened on 12 December 2026. Dates are commit dates. Search by author or topic, or filter by contribution. Forks, empty listings and exclusions remain visible. The linked files document the scope we inspected.",
  comparisons:
    "A dated comparison by question. Status indicates the type of evidence. Open a source to see its hypotheses and authorship.",
  tiers:
    "Three source controls per group. Todo takes precedence over partial, then done. A group with no applicable controls reads n/a. Expand a row for exact criteria.",
  bounds:
    "Historical register with its original evidence labels. B002 was withdrawn. Read later entries and the dossier before quoting a bound.",
  findings:
    "Author labels and historical status. P9F4 updates B27. Historical rows may disagree.",
  cutoffs:
    "Each word is a periodic lower witness. All 226 upper bounds checked. Prefix searches cover 179, checkpoint verification 46 and a state search one.",
  studies:
    "Directories under lab with tracked content. The same study can occur in both repositories.",
  claims:
    "Historical ledger excerpts, including external results. Follow the source and search for the ID.",
  gaps: "Earlier audit records. Later research may resolve individual entries.",
  conflicts:
    "Historical disputes and proposed resolutions. Status is inherited.",
  subproblems:
    "Older research questions, not a live status list. The new dossier uses a separate numbering scheme.",
  paths:
    "Git file paths across three snapshots. Identical blob IDs indicate identical contents.",
  zenodo:
    "Status at the metadata check. A 404 observation does not decide whether a deposit exists elsewhere.",
  portfolio:
    "Archive judgments and scope notes. The archive is a separate snapshot from the three Erdős sources.",
  mega: "Thematic catalogue. Source status and matching IDs do not constitute a new solution.",
  math: "Current topic labels from the Mathematics Atlas. Crosswalk links are editorial.",
};
let group = "roadmap",
  page = 0,
  hits = [],
  limit = 8,
  searchIndex = [],
  hashReady = false;
const status = (r) =>
  String(r.label || r.conclusion || r.status || r.state || r.repository || "");
function choose(g, exact) {
  group = g;
  page = 0;
  $("mobileGroup").value = g;
  for (let b of $("tabs").children) {
    b.classList.toggle("active", b.dataset.key === g);
    b.setAttribute("aria-pressed", b.dataset.key === g);
  }
  let list = data[g];
  $("filter").replaceChildren(new Option("All categories", ""));
  for (let v of [...new Set(list.map(status))].filter(Boolean).sort())
    $("filter").add(new Option(v, v));
  searchIndex = list.map((r) => JSON.stringify(r).toLowerCase());
  $("scope").textContent =
    notes[g] ||
    "Open the evidence links for the full source and proof boundaries.";
  if (exact !== undefined) $("q").value = exact ? "=" + exact : "";
  search();
}
const recordId = (r) =>
  String(
    r.id ??
      r.number ??
      (r.k && r.D ? r.k + "/" + r.D : r.path || r.title || ""),
  );
function search() {
  page = 0;
  let q = $("q").value.trim().toLowerCase(),
    words = q.split(/\s+/),
    cat = $("filter").value;
  hits = data[group].filter(
    (r, i) =>
      (!cat || cat === status(r)) &&
      (q.startsWith("=")
        ? recordId(r).toLowerCase() === q.slice(1) && q.length > 1
        : words.every((w) => searchIndex[i].includes(w))),
  );
  render();
}
function prose(s) {
  const result = el("p");
  let end = 0;
  for (const match of s.matchAll(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g)) {
    result.append(s.slice(end, match.index), a(match[1], match[2]));
    end = match.index + match[0].length;
  }
  result.append(s.slice(end));
  return result;
}
function render() {
  $("selectionInfo").textContent = "";
  const state = new URLSearchParams({
    q: $("q").value,
    status: $("filter").value,
    page: page + 1,
  });
  $("save").href = "#" + group + "?" + state;
  // Keep a typed query in the address bar so a late collection hashchange
  // restores that query instead of clearing the search. Do not rewrite the
  // address bar until the opening deep link has been restored.
  const hashGroup = location.hash.slice(1).split("?")[0];
  if (hashReady && hashGroup === group) {
    const next = "#" + group + "?" + state;
    if (location.hash !== next)
      history.replaceState(null, "", location.pathname + location.search + next);
  }
  $("export").disabled = !hits.length;
  let rows = $("rows");
  rows.replaceChildren();
  let start = page * limit;
  $("count").textContent =
    (hits.length
      ? start + 1 + "–" + Math.min(hits.length, start + limit)
      : "0") +
    " of " +
    fmt(hits.length);
  $("prev").disabled = !page;
  $("next").disabled = start + limit >= hits.length;
  $("more").hidden = $("next").disabled;
  if (!hits.length)
    rows.append(
      el("p", "No matching records. Clear filters or switch collections."),
    );
  for (let r of hits.slice(start, start + limit)) {
    let item = el("article", null, "result"),
      st = status(r),
      top = el("div", null, "meta");
    top.append(
      el(
        "span",
        [
          r.id || r.number || "",
          r.date || "",
          r.field || r.kind || r.class || r.type || names[group],
        ]
          .filter(Boolean)
          .join(" · "),
      ),
      el(
        "span",
        st,
        "status" +
          (/open|partial|withdrawn|retract|unverified|pending|conditional|404|410|draft|todo|mismatch|candidate|manuscript|excluded|no tip|mirror|harness|correction/i.test(
            st,
          )
            ? " warn"
            : ""),
      ),
    );
    item.append(top);
    if (group === "portfolio" && r.id === "R127")
      item.append(
        el(
          "p",
          "Correction E35 · The two degree-six predicates differ. The cited bridge is specific to n = 4. Read the portfolio assessment before using these endpoints.",
          "status warn",
        ),
      );
    let head =
      r.title ||
      r.object ||
      r.finding ||
      r.path ||
      r.name ||
      "Zenodo record " + r.id;
    item.append(el("h3", head));
    for (let v of [
      r.goal,
      r.summary || r.bound || r.evidence,
      r.scope || r.next,
    ])
      if (v && typeof v === "string" && v !== head) item.append(prose(v));
    let dl = el("dl"),
      detail = el("details");
    detail.append(el("summary", "Inspect record"));
    for (let [k, v] of Object.entries(r)) {
      if (k === "checks") {
        for (const control of v) {
          dl.append(
            el("dt", control.id + " · " + control.disposition),
            el("dd", control.criterion),
          );
        }
        continue;
      }
      if (
        v === null ||
        v === "" ||
        [
          "title",
          "summary",
          "goal",
          "url",
          "sources",
          "ref",
          "scope",
          "bound",
          "finding",
          "html_url",
        ].includes(k)
      )
        continue;
      dl.append(
        el("dt", k.replaceAll("_", " ")),
        el("dd", typeof v === "object" ? JSON.stringify(v) : v),
      );
    }
    detail.append(dl);
    item.append(detail);
    let links = el("div", null, "evidence"),
      urls = r.sources || [r.url || r.html_url || r.link];
    urls
      .filter(Boolean)
      .forEach((u, i) =>
        links.append(
          group === "comparisons"
            ? sourceLink(u, i, r)
            : a(
                group === "publicmap"
                  ? r.revision
                    ? "Inspect " + r.revision.slice(0, 8) + " ↗"
                    : "Repository listing ↗"
                  : urls.length > 1
                    ? "Source " + (i + 1)
                    : "Open source ↗",
                u,
              ),
        ),
      );
    if (group === "corrections")
      links.append(a("Full discussion", "Report.html#ch7"));
    if (r.record) links.append(a("Run log", "receipts/" + r.record));
    if (r.source_url && r.source_url !== r.url)
      links.append(a("Underlying project", r.source_url));
    if (r.pdfs)
      r.pdfs
        .split(" | ")
        .forEach((u, i) => links.append(a("Paper " + (i + 1), u)));
    item.append(links);
    rows.append(item);
  }
}
for (let [g, n] of Object.entries(names)) {
  let b = el("button", n);
  b.append(el("span", fmt(data[g].length)));
  b.dataset.key = g;
  b.onclick = () => choose(g);
  $("tabs").append(b);
  $("mobileGroup").add(new Option(n + " · " + fmt(data[g].length), g));
}
for (let [g, n] of [
  ["roadmap", "Decisions"],
  ["cutoffs", "Cutoff values"],
  ["findings", "Findings"],
  ["portfolio", "Archive results"],
  ["math", "Math problems"],
  ["mega", "Mega Atlas"],
]) {
  let b = el("button");
  b.append(el("strong", fmt(data[g].length)), el("span", n));
  b.onclick = () => {
    choose(g, "");
    $("explore").scrollIntoView();
  };
  $("stats").append(b);
}
$("mobileGroup").onchange = () => choose($("mobileGroup").value);
$("allDecisions").onclick = () => choose("roadmap", "");
for (const jump of document.querySelectorAll(
  'a[href="#tiers"], a[href="#publicmap"]',
))
  jump.onclick = () => {
    choose(jump.hash.slice(1), "");
    $("explore").scrollIntoView();
  };
$("prev").onclick = () => {
  page--;
  render();
};
$("next").onclick = () => {
  page++;
  render();
};
$("more").onclick = () => {
  page++;
  render();
  $("q").scrollIntoView({ block: "center" });
};
$("clear").onclick = () => choose(group, "");
$("q").oninput = search;
$("filter").onchange = search;
choose(group);
$("export").onclick = () => {
  let a = el("a");
  a.href = URL.createObjectURL(
    new Blob([JSON.stringify(hits, null, 2)], { type: "application/json" }),
  );
  a.download = "erdos142-" + group + ".json";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
};
function restore() {
  const [g, params] = location.hash.slice(1).split("?");
  if (!Object.hasOwn(names, g)) return;
  const state = new URLSearchParams(params);
  choose(g, "");
  $("q").value = state.get("q") || "";
  let requested = state.get("status");
  $("filter").value = [...$("filter").options].some(
    (o) => o.value === requested,
  )
    ? requested
    : "";
  search();
  page = Math.max(
    0,
    Math.min(
      Math.ceil(hits.length / limit) - 1,
      (parseInt(state.get("page"), 10) || 1) - 1,
    ),
  );
  render();
  $("explore").scrollIntoView({ behavior: "instant" });
  $("selectionInfo").textContent = "Selection restored.";
}
window.addEventListener("hashchange", restore);
restore();
hashReady = true;
