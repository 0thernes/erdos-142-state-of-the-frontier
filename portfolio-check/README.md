# Reproducing the portfolio chapter

**Edition 1.1.0 · 12 December 2026**

The [chapter](../Portfolio.md) compares published questions with the 0thernes research archive. This kit lets readers challenge specific finite calculations, inspect the catalogue joins and reconstruct the original public exports. The 1.0.0 exports [portfolio.json](../portfolio.json), [catalog.json](../catalog.json) and [pointers.json](pointers.json) retain their exact bytes.

## First five minutes

Run from the root of an extracted edition. These checks use the Python standard library, with Python 3.10 or newer. This edition was tested with Python 3.12. No installation of Lean, a SAT solver or project dependencies is needed.

~~~sh
python -B portfolio-check/verify.py --check
python -B portfolio-check/catalog_audit.py
~~~

The first command recomputes [receipt.json](receipt.json). The second recomputes [analysis.json](analysis.json) from the historical exports, verifies their hashes, checks identifiers and links and tests all 2,006 graph vertex deletions. Both work offline and return a nonzero status on failure. To inspect the computed values directly, run verify.py without `--check` or catalog_audit.py with `--print`. The print modes skip comparison with the saved receipts.

| Investigation | Where to start | What success establishes |
|---|---|---|
| R5 on the 25-cycle | [Finite tables](c25-witness.json) and [product checker](cycle25.py) | The finite family separations, integer code size and 15-decimal floor for this construction. |
| R5 on the 29-cycle | [Verifier](verify.py), functions cycle29 and negative_controls | The 42,050 words are distinct and free of conflicts. Their fourth root clears the reported lower bound. |
| R100 on three points | [Coordinate search](verify.py) and [partial-table search](pentagon.py) | Both lists of labeled maps agree. All relabelings are present and the orbit count agrees with Burnside’s formula. |
| R1 on multinomial bins | [Verifier](verify.py), functions multinomial, small_cases and residue_check | Exact numerator and mass checks, followed by approximate scaled residuals at nine specified lengths. The asymptotic proof remains a separate question. |
| R44 on single copies | [Verifier](verify.py), functions pauli_sign, basis_sign and contextuality | Two ways of computing signs agree. The three explicit finite configurations have the recorded violation distributions. |
| R45 or another formal claim | [Declaration pointers](pointers.json), [roles](declaration-roles.json) and the pinned source | The navigation audit locates the cited header. Reading and independently checking its mathematical meaning requires a separate review. |

These are AI-assisted reimplementations for this edition. They use different algorithms for selected comparisons but share the stated mathematical conventions and some witness data. There is no claim of a second research team, outside peer review, a complete novelty search or a fresh Lean build of these 189 files.

## Rebuild the original exports

The following command uses public GitHub reads. It runs the offline catalogue checks first.

~~~sh
python -B portfolio-check/catalog_audit.py --sources
~~~

The [source map](source-map.json) lists 202 fixed-commit public GitHub files totaling 21,191,140 bytes at retrieval. Each value is an array of raw byte length and SHA-256. The script checks every download against both values before parsing it as text. It reads in memory with up to five workers. It does not run upstream code, resolve branch names or request a GitHub token. A network error, unavailable file or changed digest fails reconstruction. These are different from a failed mathematical check.

[Rebuild](rebuild.py) combines these inputs with [observations.json](observations.json). The outputs must equal the three historical exports byte for byte, including UTF-8 encoding, two-space indentation and CRLF line endings. The same pass checks all 711 declaration roles, extracts the C₂₅ letter rows, compares the C₂₉ quotient representatives and reconstructs the citation and crosswalk counts. The script also accepts a directory of already obtained, unmodified raw files. Each path is `REPOSITORY/FULL_COMMIT/REPOSITORY_RELATIVE_PATH`, without a GitHub owner prefix. For example the archive’s ledger is nested under its repository slug and full commit, followed by `registry/RESULTS_LEDGER.json`.

~~~sh
python -B portfolio-check/rebuild.py --from-dir raw-sources
python -B portfolio-check/rebuild.py --sources --output comparison-copy
~~~

The optional output must be a new directory with an existing parent. It contains the three reconstructed exports after successful comparison. No mode changes the shipped results.

**What the source map covers.** Four files from the research archive supply the result ledger, historical bridge, project mirror and theory index. Five from the Mathematics Atlas supply problem statements, dossier counts, a citation log and two LeftToSolve summaries. Four from Mega-Atlas supply the CSV, Markdown row positions and two LeftToSolve summaries. The remaining 189 files are the Lean sources identified by the result ledger. Hashes record file identity. They do not bind an author, prove a timestamp or attest to correctness.

**What the historical observation file supplies.** The public GitHub sample recorded 119 repositories and excluded 30 forks. The remaining 89 entries supply observed default branch commits and dates, archived flags, rollups, descriptions and reading groups. The file also preserves topic pairs and scope notes chosen during this review. The source map cannot regenerate those judgments, a past GitHub rollup or the account’s historical repository list from a later search. It does not contain all 89 README files, the texts of all cited papers, the external problem mirrors or the complete upstream repositories. The source check never treats a new head as a substitute for an unavailable historical commit.

## Field dictionary

All three exports are UTF-8 JSON arrays. A count is an integer, a flag is a boolean and a list is an array. IDs are strings, including the leading R in ledger IDs. Use the ID and kind when joining tables. Keep the historical order for the parallel role list.

### Shared catalogue and portfolio fields

| Key | Meaning |
|---|---|
| `id`, `kind` | Stable exported identifier and row type. The portfolio uses `R1` through `R127` or `repo/SLUG`. The catalogue uses a mathematics slug or a Mega problem ID. |
| `repository` | Public repository slug. For a result this names the underlying research repository, even though the ledger itself sits in the archive. |
| `title`, `summary` | Source title and statement or question. Repository rows use editorial descriptions. Mathematical qualifications can also be present in the original source. |
| `status` | A source classification for mathematical rows, or an editorial reading group for a repository. Compare values within the same kind. |
| `scope` | A selected limitation, editor's note, problem type or repository status summary. Consult the complete limitations for a ledger entry. |
| `url`, `source_url` | Reader-facing reference and primary evidence or data location, respectively. A ledger row links to the archive and then its first declaration, or the audited tree if no declaration is listed. A repository row links to the README and then the tree. A catalogue row links to a dossier or Markdown line and then the source dataset. |
| `attribution`, `license` | Origin and changes for the imported fields. The license URL appears on result and catalogue rows. Repository entries carry editorial descriptions and link to projects under their own terms. |

### Portfolio records

| Key | Meaning |
|---|---|
| `evidence` | Archive evidence label or the basis for a repository description. The archive supplies its own assessment. |
| `archive_id`, `audit_pin` | Identifier in the research archive and exact commit named by the result ledger. |
| `audit` | Source object with date, rebuild, fidelity and prior_work. NONE_FOUND records the outcome of a search with limits. NOT_SEARCHED records the absence of a search. |
| `statement_review` | Readable version of the archive’s fidelity field. Match, Narrower or Statement unaudited. |
| `same_as_sampled_head` | True when the result’s audited commit equals the sampled default-branch commit. A different commit can be a documentation change. |
| `limitations`, `lean_pointers` | Source list of caveats and number of declaration citations, including repeats and definitions. |
| `related_mega_ids` | Surviving links inherited from the archive ID. A single project can cover different mathematical claims. |
| `sampled_head`, `head_commit_date` | Observed repository commit and its commit time. The timestamp is distinct from the date of sampling. |
| `check_rollup_at_sample` | Historical GitHub aggregate check state. “No rollup” gives no evidence either way. |
| `archive_ids`, `archive_pin`, `ledger_ids` | Mirror IDs for that repository, the mirror's pinned commit or null, and linked result IDs. Empty lists represent a missing association in that index. |

### Catalogue records

| Key | Meaning |
|---|---|
| `field` | Mathematics field or Mega superdomain. Mega’s broader grouping is `pillar`. |
| `crosswalk` | Related IDs in the other Donahue catalogue. Both directions are checked. The mapping is editorial and can be many-to-many. |
| `external_matches` | Number of stored LeftToSolve matches for this ID, counting all returned relation types. The linked texts and identifiers from that external mirror are excluded. |
| `rank`, `paper_entries`, `people_entries` | Mathematics dossier rank and listed paper and person counts. Repeated entities across dossiers contribute again. |
| `related_ids` | Directed editorial references to other Mega nodes. For the connectivity test, the checker adds the reverse of every edge and removes repeats. |
| `archive_links` | Historical archive IDs whose stored relation mentions this Mega node. The 2,000-row bridge and the 2,006-row catalogue describe different snapshots. |

### Reference and receipt fields

Each entry of [pointers.json](pointers.json) has a result `id`, source `declaration`, one-based `cited_line`, observed `token_line`, adjusted GitHub `url` and raw file `sha256`. The corresponding entry of [declaration-roles.json](declaration-roles.json) is either `theorem` or `def`. The list is aligned by array position. Four R102 references needed a three-line correction. Two R6 citations also occur in R40. The script requires exactly one candidate header matching the final identifier within three lines of the cited line. This is a lexical search, so overloads, comments, macros and namespaces still need human attention.

[Analysis](analysis.json) records the seven frozen input digests, counts, coverage tables, role counts and control results. The field `review_ids` lists 30 candidates meeting the archive's proposed-result, statement-match and no-prior-result-found filters. The field `same_pin_review_ids` lists the 12 with unchanged sampled heads. The graph section records unordered edges, directed links and breadth-first distances from COMB-039 in the undirected graph. Removing each vertex separately and starting a fresh traversal tests whether one missing vertex can disconnect the graph. None can. These checks do not establish proof dependencies.

[Receipt](receipt.json) records finite counts and ranges grouped by task. In R5_C25, `weights` contains exact integers for each output family. The final cardinality has 158 digits. Use arbitrary-precision integers to read it. A browser or spreadsheet that converts JSON numbers to ordinary floating point can lose exact digits. In R100_pentagon, `labeled_sha256` hashes the lexicographically sorted tables, each stored as nine output pairs in row-major input order with one byte per coordinate. R44’s `violations` keys are violation counts and the values are assignment frequencies. R1 evaluates residuals at 50-digit decimal precision and prints 12 fractional digits. A printed decimal is a sample, with no certified asymptotic error interval.

## Three checks worth repeating by hand

1. **Follow a claim through its definitions.** Filter the pointer list on R2 and keep its corresponding roles. In Challenge.lean, T1_DigitSumDichotomy defines the proposition with a prime modulus, access bound at least one and coefficient condition for degrees at least two. In Solution.lean, t1_digit_sum_dichotomy is the theorem. A check of the header alone says nothing about whether the encoded passive-register model matches a proposed application. To report a full replay, retain the exact statement, relevant definitions, toolchain and dependency pins, proof checker versions, axiom output and any external premises.
2. **Trace the catalogue coverage.** Follow the mathematics slug `erdos-szemeredi-asymptotic-bounds` to COMB-039 and back. Observe the difference in lengths quantified. Its empty `archive_links` list does not contradict the existence of R114, R126 and R127. Two archive build entries held no links at all. Four other entries refer to QIT-001 or ANA-001, which have no current row. The surviving 150 pairs reach 97 Mega nodes. Another check on the raw Mega crosswalk finds 62 solved flags. The 27 primary and 30 variant flags comprise its reported 57 signals. The five related flags fall outside that signal list. A variant can have a solution while the full question remains open.
3. **Test whether the checker fails when it should.** Six mathematical controls include a duplicate representative, an adjacent pair, a conflict across the 25-cycle boundary, a duplicated product word, a nonidentity Pauli product and an imaginary phase. Twelve catalogue controls cover duplicate IDs and JSON keys, a moving URL, changed bytes, incorrect commit, digest and line, an asymmetric link, a self-loop, two bad declaration searches and a graph with a cut vertex. These tests target known failure modes. Passing them leaves room for other mistakes.

## Attribution

Alexander Stephen Donahue curated the research archive and both catalogues. Their selected fields and the modifications are credited in the [chapter](../Portfolio.md) and in the rows themselves. The C₂₅ checker uses the T3c, T3e and C4b substitution data of Buys, Polak and Zuiddam as formalized by Donahue, extracted as letter strings. Donahue’s 50 numerical quotient representatives for C₂₉ are encoded as integers in the verifier. [Third-party notices](../THIRD_PARTY_NOTICES.md) identify the public source files and their terms. The scripts, comparisons and editorial joins were prepared with OpenAI Codex assistance. The checks add no claim of mathematical priority or independent human review.
