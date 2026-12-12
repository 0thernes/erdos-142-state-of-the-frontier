"use strict";
const el = (id) => document.getElementById(id),
  db = JSON.parse(el("panel").textContent);
function write(id, s) {
  el(id).textContent = s;
}
function integer(id) {
  const x = el(id),
    n = Number(x.value);
  if (
    x.value.trim() === "" ||
    !Number.isSafeInteger(n) ||
    n < +x.min ||
    n > +x.max
  )
    throw Error("Use a whole number within the limits.");
  return n;
}
function calc(id, out, fn) {
  function run(e) {
    if (e) e.preventDefault();
    try {
      write(out, fn());
    } catch (err) {
      write(out, err.message);
    }
  }
  el(id).onsubmit = run;
  el(id).oninput = () => write(out, "Recalculate after changing an input.");
  run();
  return run;
}
function fraction(a, b) {
  let x = a,
    y = b;
  while (y) [x, y] = [y, x % y];
  return a / x + "/" + b / x;
}
const check = calc("periodic", "periodOut", () => {
  const k = integer("pk"),
    p = integer("pp"),
    D = integer("pd"),
    input = el("set")
      .value.trim()
      .split(/[,\s]+/);
  if (input.some((v) => !/^\d+$/.test(v) || +v >= p))
    throw Error("Enter residues between 0 and " + (p - 1) + ".");
  const A = new Set(input.map(Number)),
    distinct = el("distinct").checked;
  for (let d = 1; d <= D; d++)
    for (const a of A) {
      let seq = Array.from({ length: k }, (_, j) => (a + j * d) % p);
      if (distinct && new Set(seq).size !== k) continue;
      if (seq.every((n) => A.has(n)))
        return "Fails at step " + d + " · " + seq.join(" → ");
    }
  return (
    "Pass · density " +
    fraction(A.size, p) +
    " · steps 1–" +
    D +
    (distinct
      ? " · distinct residues only."
      : " · periodic lower witness only.")
  );
});
el("tamper").onclick = () => {
  el("periodic").reset();
  el("set").value += " 2";
  check();
};
el("restoreSet").onclick = () => {
  el("periodic").reset();
  check();
};
const ratioString = (r) =>
  "D = " + r.id + " · " + r.doubled + " ÷ " + r.density + " = " + r.summary;
function showRatio() {
  const d = integer("dd");
  write("ratio", ratioString(db.ratios[d - 1]));
  write(
    "pattern",
    "Period " + db.words[d - 1].length + " · " + db.words[d - 1],
  );
}
el("dd").oninput = showRatio;
showRatio();
write("ratios", db.ratios.map(ratioString).join("\n"));
el("borrow").onclick = () => {
  let d = integer("dd"),
    w = db.words[d - 1];
  el("pk").value = "3";
  el("pp").value = w.length;
  el("pd").value = d;
  el("set").value = [...w].flatMap((x, i) => (x === "1" ? [i] : [])).join(" ");
  el("distinct").checked = false;
  check();
  el("pk").focus();
};
calc("rounding", "roundOut", () => {
  const L = Math.log(integer("n")),
    x = Math.sqrt((2 * L) / Math.LN2),
    near = Math.round(x),
    lo = Math.floor(x),
    hi = Math.ceil(x);
  const loss = (d) => (Math.LN2 * (d - x) ** 2 * Math.sqrt(L)) / d,
    opt = loss(lo) <= loss(hi) ? lo : hi;
  return (
    "Scaled loss · x = " +
    x.toFixed(5) +
    "\nNearest d = " +
    near +
    " → " +
    loss(near).toFixed(8) +
    "\nOptimal d = " +
    opt +
    " → " +
    loss(opt).toFixed(8)
  );
});
calc("convert", "converted", () => {
  let r = Number(el("lambda").value);
  if (!(r > 0 && r < 1)) throw Error("Require 0 < λ < 1.");
  const C = Math.sqrt(-8 * Math.log2(r));
  return (
    "Base two " +
    C.toFixed(9) +
    " · natural " +
    (C * Math.sqrt(Math.LN2)).toFixed(9)
  );
});
calc("logconcave", "lcOut", () => {
  const [l, m, r] = ["left", "center", "right"].map((id) => {
    let s = el(id).value.trim();
    if (!/^\d{1,500}$/.test(s))
      throw Error("Use nonnegative integers of up to 500 digits.");
    return BigInt(s);
  });
  const delta = m * m - l * r;
  return (
    m * m +
    " − " +
    l * r +
    " = " +
    delta +
    " · " +
    (delta < 0 ? "log-concavity fails" : "inequality holds here")
  );
});
function excess() {
  let q = integer("blocks"),
    n = 19 * q + 5,
    u = 91316292 * q + 40000000;
  write(
    "excess",
    q +
      " blocks · N = " +
      n +
      "\nTrial " +
      (u / 1e7).toFixed(7) +
      " vs " +
      n / 2 +
      " · " +
      (u < n * 5e6 ? "below half for this remainder" : "insufficient"),
  );
}
el("blocks").oninput = excess;
excess();
calc("sub", "subOut", () => {
  let a = integer("a"),
    b = integer("b");
  function model(n) {
    let t = Math.log(n),
      p = 0.3 * (Math.sqrt(1 + t) - 1);
    for (let i = 2; i < t; i *= 2) p += 0.3 * Math.min(1, t - i);
    return n * Math.exp(-p);
  }
  return ["floor", "ceil"]
    .map((name) => {
      const u = (n) => Math[name](model(n));
      return (
        name +
        " · " +
        u(a + b) +
        " ≤ " +
        u(a) +
        " + " +
        u(b) +
        " · " +
        (u(a + b) <= u(a) + u(b) ? "holds here" : "fails")
      );
    })
    .join("\n");
});
function moment() {
  let t = integer("round");
  write(
    "moment",
    "t = " +
      t +
      " · lower bound " +
      fraction(2 * (t + 1), t * t + 3 * t + 3) +
      (t === 3 ? " · improved to 952/2475 in the dossier." : ""),
  );
}
el("round").oninput = moment;
moment();
const quiz = [
  [
    "Which set contains a triple?",
    "1, 2, 4, 5",
    "1, 3, 5, 8",
    1,
    "The second contains 1, 3, 5.",
  ],
  [
    "A full line in AG(3,5) has how many sites?",
    "Five",
    "Three",
    0,
    "A nonzero direction has five distinct multiples.",
  ],
  [
    "A line-free set of size 71 leaves a blocker of size…",
    "55",
    "54",
    1,
    "125 minus 71 is 54.",
  ],
  [
    "Does a known 70-point example alone settle the maximum?",
    "Yes",
    "No",
    1,
    "Existence gives the lower direction only.",
  ],
  [
    "A periodic word avoids steps 1 to 26. Must it avoid 27?",
    "No",
    "Yes",
    0,
    "A word of period 27 repeats selected positions.",
  ],
  [
    "Which precision suffices for a ratio-one equivalent?",
    "Bounded error in the logarithmic deficit",
    "An error tending to zero",
    1,
    "Exponentiating an error tending to zero gives a factor tending to one.",
  ],
  [
    "Does a smaller coefficient help at the same power in a construction?",
    "Yes",
    "No",
    0,
    "It decreases the exponential loss.",
  ],
  [
    "Is the nearest integer always optimal for the scaled loss?",
    "Yes",
    "No",
    1,
    "N = 69 gives different choices.",
  ],
  [
    "What does a failed block estimate refute?",
    "The argument as stated",
    "The desired inequality automatically",
    0,
    "An upper estimate can be too loose.",
  ],
  [
    "Does log-concavity failure disprove unimodality?",
    "No",
    "Yes",
    0,
    "A decreasing tail can violate log-concavity.",
  ],
  [
    "A Lean proof checks the lower example. Does it certify C++ search completeness?",
    "Yes",
    "No",
    1,
    "The search is outside the theorem statement.",
  ],
  [
    "Does a proof for one fixed unidentified adjacent pair identify j = 3?",
    "No",
    "Yes",
    0,
    "An existential statement leaves the index unknown.",
  ],
];
quiz.forEach(([q, a, b], i) => {
  let field = document.createElement("fieldset"),
    title = document.createElement("legend");
  title.textContent = i + 1 + " · " + q;
  field.append(title);
  [a, b].forEach((t, k) => {
    let label = document.createElement("label"),
      radio = document.createElement("input");
    radio.name = "q" + i;
    radio.type = "radio";
    radio.value = k;
    label.append(radio, " " + t);
    field.append(label);
  });
  el("questions").append(field);
});
function result() {
  let f = new FormData(el("quiz")),
    responses = quiz.map(([q, a, b, answer, why], i) => {
      let value = f.get("q" + i);
      return {
        question: q,
        chosen: value === null ? null : [a, b][+value],
        correct: value === String(answer),
        why,
      };
    });
  return {
    edition: db.version,
    score: responses.filter((x) => x.correct).length,
    responses,
    calculations: [...document.querySelectorAll("output:not(#score)")].map(
      (x) => [x.id, x.textContent],
    ),
  };
}
el("quiz").onsubmit = (e) => {
  e.preventDefault();
  let r = result();
  write(
    "score",
    r.score +
      " / 12\n" +
      r.responses
        .map(
          (v, i) =>
            i +
            1 +
            (v.correct ? " ✓ " : v.chosen ? " × " : " skipped ") +
            v.why,
        )
        .join("\n"),
  );
};
el("quiz").onreset = el("quiz").onchange = () =>
  write("score", "Check your answers when ready.");
el("download").onclick = () => {
  let a = document.createElement("a");
  a.href = URL.createObjectURL(
    new Blob([JSON.stringify(result(), null, 2)], { type: "application/json" }),
  );
  a.download = "erdos142-lab.json";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
};
