# Reading the registers

The [corpus](corpus.json) pins three research trees. [Paths](paths.csv) counts Git paths and blob identities separately. FINDINGS.tsv and BOUND_ZOO.csv retain source bytes and external terms in this directory. Their JSON counterparts add links. Status fields can include retractions and historical claims. The [edition review](../Dossier.md) evaluates the objectives separately.

- **Research.** Claims, gaps, conflicts and subproblems include material from earlier audits. Use study and source IDs to trace them. Read [the paper register](papers.csv) as a file inventory. Duplicate blob identities are expected.
- **Verification.** [Cutoffs](cutoffs.csv) lists a binary periodic word and exact rational density per pair. [Ratios](ratios.csv) divides the triple density at 2D by that at D. [Replay records](replays.json) link selected upstream checks to file hashes. [Citations](citations.json) captures link observations, including withdrawals.
- **Publication.** [Inputs](inputs.json) records 14 supplied editions by name and digest. [Corrections](corrections.json) adjudicates 23 reports. [Checklist](checklist.csv) and [paper review](release-review.json) distinguish established and outstanding items. See [external terms](../THIRD_PARTY_NOTICES.md) before reuse.
- **Revision.** [Edition audit](edition-audit.csv) compares the union of tracked paths with v1.0.0. It uses the historical Git blob ID and a SHA-256 of current bytes. The audit itself and SHA256SUMS cannot contain their own digests. The manifest covers the audit and the release digest covers the packaged manifest. An identical digest indicates unchanged content. Research evaluation is documented separately.

The two verbatim upstream notices use relative links in their original repository contexts. For the Atlas notice see [REUSE.toml at the source revision](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/REUSE.toml). The dossier notice refers to the [dossier license](dossier-LICENSE).

## Regeneration

From the root after all exports and documentation are current, stage the reviewed files. Run `python -B edition.py --write` in a checkout containing tag v1.0.0. This refreshes both llms-full.txt and the audit. Stage those two files, run `python -B release.py --manifest`, stage SHA256SUMS and run `python -B release.py --check` and `python -B verify.py --full`. Do this only when preparing a new edition. To check an existing one use `python -B verify.py` without writing any records.

The manifest generator checks the chapter text, inventory and per-file edition digests before writing. If it rejects an edit, inspect the changed inputs first. For an intended revision regenerate and stage both the consolidated text and audit together. The publication tests alter one chapter, the export, a file digest, an inventory row and the tracked file list in memory. Each change must be rejected before a new manifest can be produced.

## Public comparison and review tables

The [22 comparisons](comparisons.json) identify specific research questions and results. F01–F22 are field-guide IDs in that collection. The [30 groups](tiers.json) contain the three criteria and evidence paths behind each review question. Run `python -B review.py` to check the mapping or `python -B review.py --write` to regenerate it while preparing a new build. The 43-question paper assessment records the original pre-publication snapshot. Its three release-specific questions were resolved for [1.1.0](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases/tag/v1.1.0) and must be checked independently for later versions.
