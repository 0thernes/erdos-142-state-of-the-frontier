# Operating a static edition

Run commands from the edition root with Python 3.12. Reading the extracted documents needs no Python configuration. Keep the original release intact and rebuild only in a disposable copy. See the [architecture](ARCHITECTURE.md) and [replication guide](../REPLICATION.md).

## Configuration

No required environment variables or credentials. The [example](../.env.example) documents shell settings. The scripts do not load a dotenv file.

| Optional setting | Type and default | Use |
|---|---|---|
| `CHROME` | Executable path, unset | Rendering and browser checks. The builder tries an existing path, standard Windows Chrome and Edge locations, then Playwright Chromium. |
| `CXX` | Compiler executable, `g++` | Optional C++17 checks in the finite kit. Supply a compatible compiler without extra arguments. |
| `PYTHONUTF8` | Python flag, platform default | Set to `1` for UTF-8 console and file handling. |

Use a clean environment without optimization flags or secrets. The optional replay scripts set their own Lean toolchain and temporary paths. The paper builder fixes its source date internally. [Requirements](../requirements.txt) cover rendering and full tests. Tectonic, Lean and the optional research toolchains are separate.

## Health and diagnostics

1. Run `python -B verify.py`. A successful run exits zero and prints the checks performed. For a current main checkout also run `python -B release.py --check`. No persistent service or health endpoint is required.
2. For output checks install the rendering dependencies and Playwright Chromium as described in [replication](../REPLICATION.md), then run `python -B verify.py --full`. Inspect the first failed check or traceback. Keep the version, command, exit status and sanitized diagnostic. The saved [receipts](../receipts) record selected research runs. They do not log reader activity.
3. On a digest mismatch, compare a fresh extraction against a trusted copy and check line endings. Preserve the failing bytes for investigation. Regenerating the manifest would hide the difference. On a missing browser, verify the executable path or Playwright installation.
4. In a disposable build copy, leave the distributed manifest intact and check regenerated presentations separately. Run `python -B prepare.py`, then `python -B build.py`. The short paper has its own `python -B paper/build.py` step. Run `python -B tests/rendered.py` and inspect pagination, diagrams and labels. A content check on regenerated files does not attest to the original release bytes.

## Advisory size budgets

These limits flag growth in the uncompressed standalone pages. Measurements are from the 1.3.0 working build on 12 December 2026. Recheck after regeneration. These are local observations with no claim about page latency or continuous monitoring.

| File | Review above | Observed bytes |
|---|---:|---:|
| Atlas.html | 10 MiB | 7,842,062 |
| Lab.html | 100 KiB | 48,082 |

~~~sh
python -c "from pathlib import Path; print({p: Path(p).stat().st_size for p in ('Atlas.html','Lab.html')})"
~~~

If a page exceeds its budget, compare the embedded record counts and check for duplicate payloads before removing evidence.

## Preservation, rollback and upgrades

Keep the tagged v1.0.0, v1.1.0, v1.2.0 and v1.3.0 editions separate. Extract an upgrade into a new directory, check its checksum and manifest, then switch the entry point. Roll back by reopening a verified older directory. No database migration is involved. Catalogue consumers can retain the same three historical exports across those editions. Read [changes](../CHANGELOG.md) and [corrections](../Corrections.md) before carrying conclusions forward. Document a future field or command replacement and its migration example before removing the old form.

See the [v1.4.0 archive check](../REPLICATION.md#1--check-the-distributed-edition) for the tagged release and its historical CRLF manifest. For an independent backup, retain the tagged source history, release archive and checksum on separate storage. Restore into an empty directory and rerun the portable check. Record the tag, digest and result. This guide does not establish an offsite mirror or a completed restore test.

For a hosted copy, check the deployment’s source revision, open the Atlas and Lab, and follow the report and paper links. For a release with an artifact attestation, compare its subject digest, repository and workflow against the file being checked. A hosted page and a build record provide different evidence from a verified mathematical result.
