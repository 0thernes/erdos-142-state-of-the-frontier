# Architecture decision records

These records describe the design in edition 1.1.0, dated 12 December 2026. When a decision changes, add a record citing the one it supersedes.

[001 · Frozen inputs](#001--frozen-inputs) · [002 · Static readers](#002--static-readers) · [003 · Separate checks](#003--separate-checks)

## 001 · Frozen inputs

**Status** Accepted.

**Context** A repository head, issue state or bibliography can change between the report and a reader’s audit.

**Decision** Retain commit IDs, dated observations, original registers and a digest manifest. Keep the archive wording and place subsequent qualifications beside the analysis.

**Alternative considered** Requerying live sources on every build would show later changes and lose the historical comparison.

**Consequence** A new edition can correct interpretation while preserving cited versions. Historical rollups and editorial judgments must travel with the [source records](../../portfolio-check/README.md).

## 002 · Static readers

**Status** Accepted.

**Context** Readers need to search evidence from a downloaded directory with no account or network connection.

**Decision** Embed the records, styles and JavaScript in each interactive document. Use local JSON downloads for exports. Keep sibling files together for navigation.

**Alternative considered** A hosted search API would make each query depend on an available service and move search terms off the device.

**Consequence** The Atlas is larger than a shell page and must be regenerated when records change. [Size checks](../operations.md) make that cost visible.

## 003 · Separate checks

**Status** Accepted.

**Context** Checking a digest, reproducing a finite witness, rendering a PDF and replaying a search use different dependencies and answer different questions.

**Decision** Keep the standard-library verification path separate from rendering and from optional source computations. Record the scope of each replay.

**Alternative considered** One command that always executes upstream code would require a compiler, proof tools and other dependencies even to inspect existing evidence.

**Consequence** A basic pass cannot certify a fresh solver run. The [replication guide](../../REPLICATION.md) gives the stronger checks and their prerequisites.

## 004 · Separate distributed integrity from rebuilt content

**Edition 1.2.0** refines decision 003. A distributed edition must have its complete checksum manifest. A separate presentation test exercises regenerated files in a disposable working copy. This preserves a strong check for missing metadata while allowing differences in rendering time, browser and fonts.
