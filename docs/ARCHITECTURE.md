# How the edition fits together

[Reader questions and glossary](faq.md) · [Design decisions](adr/README.md) · [Operations](operations.md) · [Privacy](privacy.md)

The edition is a set of static documents and local checks. The browser reads embedded JSON. There is no application server, account store or live database. The [replication guide](../REPLICATION.md) separates reading the edition, rebuilding presentations and rerunning research.

## From evidence to outputs

~~~text
Pinned public Git trees ── collect.py, history.py ──► source registers in data/
Dated observations ────────────────────────────────► issues, runs, citations
Saved command receipts ──┐
Finite evidence ─────────┼── prepare.py ───────────► replays, cutoffs, ratios
roadmap.txt ─────────────┘                           and Dossier.md
Public catalogue inputs + editorial observations
               └── portfolio-check/rebuild.py ─────► comparison with frozen
                                                     catalog.json, portfolio.json
                                                     and declaration pointers

review.py + readiness.py ───► tiers, review questions and control matrix
Registers + comparisons + catalogues + templates + chapters + Dossier.md
               └── build.py ──┬──► Report.md, report and dossier HTML/PDF
                               ├──► Atlas.html, Lab.html, Preview.png
                               └──► Evidence.xlsx
Witness70.lean + VERSION + paper/*.tex
               └── paper/build.py ─────────────────► WhitePaper.pdf

Edition files ─── verify.py ──► local checks, optional browser and document tests
Tracked files ─── release.py ─► SHA256SUMS, versioned ZIP and checksum
~~~

The diagram groups related inputs. Each script reads its own subset. The arrows show data flow, not the order for preparing a release. See [operations](operations.md) for that sequence.

## Where to change something

| Change | Maintained input | Check |
|---|---|---|
| Research conclusion | Relevant chapter, [roadmap](../roadmap.txt) and [corrections](../Corrections.md) | Compare the original statement and limitations with every displayed version. |
| Public repository decision | [Screened records](../data/publicmap.json) and [appendix renderer](../research_index.py) | Compare with the pinned files and run `python -B research_index.py`. |
| Finite calculation | [Evidence kit](../finite-check/README.md) | Distinguish a saved run from the optional new calculation. |
| Project or problem mapping | [Portfolio inputs and field dictionary](../portfolio-check/README.md) | Compare both directions and retain the source dates. |
| Atlas or lab interaction | [Atlas template](../atlas-template.html) and [web sources](../web) | Inspect local exports and run the full browser checks. |
| Paper illustration | [Witness encoding](../formal/Witness70.lean) and [paper builder](../paper/build.py) | Confirm five planes, 70 marked positions and correspondence with the witness. |

The offline verifier reads local evidence. Optional research replay executes upstream code and belongs in an isolated environment. A successful file comparison says nothing about whether a theorem has the intended hypotheses. See the [audit](../Audit.md).
