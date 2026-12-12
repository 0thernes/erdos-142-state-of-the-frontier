# Security and integrity

[Report a vulnerability privately](https://github.com/0thernes/erdos-142-state-of-the-frontier/security/advisories/new). Private reporting is enabled for this repository. Keep credentials, private data, executable demonstrations and detailed personal paths out of public issues. Include the version or commit, affected file, a minimal sanitized reproduction and the impact. For mathematical errors use the [correction form](https://github.com/0thernes/erdos-142-state-of-the-frontier/issues/new/choose).

## Support and response

The latest 1.x release receives fixes. Earlier snapshots are preserved for citation. The maintainer can confirm the affected versions, reproduce in an isolated copy, publish a corrected tag with an advisory or erratum, and mark an affected release in its notes. No guaranteed response time is offered. For a suspected compromised release, stop using it and compare against a trusted earlier tag.

## Threats and controls

| Concern | Control and residual risk |
|---|---|
| A substituted archive or hidden extra file | Check the published asset digest and the tracked manifest. Matching hashes depend on trusting the reference. Check GitHub provenance for tagged subjects separately. |
| Untrusted source text in the browser | The explorer builds records as text nodes and escapes embedded JSON. Lab inputs stay local. Evidence links can lead to third-party sites. |
| Spreadsheet interpretation | Text fields are stored as text and checked for formula cells. Import raw CSV or TSV as text with automatic formula interpretation disabled. |
| Code execution during reproduction | Read scripts first. Use a clean, unprivileged environment without tokens. The basic verifier uses the standard library. Optional replay runs original project code. |
| Workflow privileges | Tests have read access. Deployment and provenance run in separate jobs on trusted refs. The site publishes an explicit file list. |

See [replication](REPLICATION.md) and [the release history](CHANGELOG.md) for archive verification and corrections. There is no hosted data-entry service. The lab can export locally generated files. Never include personal notes in a public reproduction.
