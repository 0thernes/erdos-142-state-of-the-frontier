# Reading the test results

Run `python -B verify.py` at the root. [Contract tests](contracts.py) compare two ways of indexing periodic words using 1,200 deterministic cases and check selected exact fractions and negative examples. The [browser suite](browser.py) exercises the quiz, bad inputs, deep links and both downloads in Chromium. Use `python -B verify.py --full` for those interactions, presentation checks and portable tests. [Replication](../REPLICATION.md) lists dependencies. The native searches and Lean checks have separate instructions.

The [accessibility test](accessibility.py) is optional and takes a path to axe.min.js as described in the [audit](../docs/RECHECK.md). Use [rendered.py](rendered.py) in a rebuilt directory. It checks presentation consistency, without replacing the mandatory hash check for distributed files.
