# Contributing a correction or reproduction

Choose the [appropriate form](https://github.com/0thernes/erdos-142-state-of-the-frontier/issues/new/choose). A runnable small counterexample is particularly useful. Supply the edition, theorem or record ID, hypotheses, evidence, expected result and observed result. For priority corrections give the earliest verifiable publication date, version, page, logarithm base, ambient space and quantifiers.

1. Start from a clean tag. Record the Git revision and toolchain. Preserve original observations and source notices.
2. Edit the owning source listed in [the architecture guide](docs/ARCHITECTURE.md). Add a regression example that distinguishes the old claim from the new one.
3. Rebuild in a disposable copy using [the replication guide](REPLICATION.md). State which tests you ran, which assumptions remain and how AI tools contributed.
4. Propose a versioned correction in [ERRATA.md](ERRATA.md). Avoid retroactive credit changes or replacing a tagged file. An earlier source changes attribution even when it leaves a proof intact.

Only submit material you have the right to share. Original contributions follow the [Apache license](LICENSE). List external materials and exceptions in [the notices](THIRD_PARTY_NOTICES.md). Follow the [conduct policy](CODE_OF_CONDUCT.md).
