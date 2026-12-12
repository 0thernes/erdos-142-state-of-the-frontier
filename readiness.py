"""Editorial checklist mapping for this release, plus a deliberately narrow file-presence test on the source projects."""
from collect import *
items={}
def note(ids,state,observation):
 for k in ids.split():
  assert k not in items,k
  items[k]=state,observation
note('A01 A03 A04 A33 A42 A44','Documented','README covers opening, filters, examples, versions, reproduction and status. Verify from a newly extracted package.')
note('A02 A11','External','The README links to GitHub Actions and release v1.0.0. Check the live links for current hosted status.')
note('A19 A26 A27 A30','External','Check repository settings separately. The frozen files cannot establish a live GitHub setting.')
note('A05','Included','Preview.png is a browser rendering of the working atlas.')
note('A06 A39','Scoped','See THIRD_PARTY_NOTICES.md and the original licenses. No new blanket license granted over external works.')
note('A07 A08','Partial','Edition 1.0.0 is dated and documented. Match VERSION to the release tag. Some display strings are also stored in templates.')
note('A09 B04 B05 B06 B08 B11 B40 B41 B42 B43','Included','Dossier decisions, verification scripts, receipts, finite controls, audit limits and reproduction instructions. Scope varies by claim.')
note('A10 A25','Prepared','A read-only Linux and Windows workflow runs the offline package checks. Check the Actions page for the result on a given commit.')
note('A12 A13 A22','Included','Standard text settings, generated-file exclusions and CITATION.cff.')
note('A16','Included','SECURITY.md distinguishes public mathematical corrections from private reports and explains file verification.')
note('A14 A15 A17 A18 A20 A21 A29 A31 A32 A43','Partial','Review, maintenance and reproduction guidance is consolidated in README, Audit and the evidence kits. Full community template set is not included.')
note('A23','External','Release history and commit dates are recorded separately by GitHub.')
note('A24 A45 B35 B36','Partial','Public-scope inputs, path and secret-pattern screening, offline display and package checks. No formal security assessment or SBOM.')
note('A28 A34 A35 A36 A37 A40 A41','Outside scope','Static review with no online service, model runtime, mutable store or hosted deployment.')
note('A38','Partial','Semantic sections, text labels, keyboard controls, contrast, mobile checks and tagged PDF output. No full accessibility audit or translations.')
note('B01 B02 B03','Partial','Hashed source snapshot and package, recorded tools, clean extraction and data checks. Browser PDF metadata and environment can vary. No byte-identical regeneration claim.')
note('B07 B09 B10 B13 B14 B21','Selected checks','See finite controls, corrupted-input rejection and the interactive acceptance checks. No exhaustive mutation or property coverage claimed.')
note('B12','Selected checks','Independent prefix, plane, catalogue and cycle calculations are limited to the stated cases.')
note('B15 B16 B17 B18 B19 B23 B24 B25','Not assessed','No additional qualification for this engineering control in the research edition.')
note('B20','Included','Exact fractions and integers used in finite checks. Coefficient comparisons are rounded and identify the log base.')
note('B22','Selected checks','Proof receipts cover named upstream declarations. No claim that the review or all source papers are formalized.')
note('B26 B27 B28 B29 B30 B31 B32 B33','Outside scope','Evidence census and deterministic comparisons. No sampled model benchmark, statistical generalization or prospective experiment.')
note('B34 B44 B45','Partial','Adversarial cross-reading and independent implementations inside this review. External human refereeing and full third-party replication remain outstanding.')
note('B37 B38 B39','Included','SHA-256 manifest, Git blob inventory and original source pins. No signed third-party attestation.')
def build_checks():
 rows=list(csv.DictReader((out/'checklist-keys.csv').open(encoding='utf8')))
 assert len(items)==len(rows)==90
 paths={k:set() for k in repos}
 for x in csv.DictReader((out/'paths.csv').open(encoding='utf-8-sig')):paths[x['repository']].add(x['path'])
 files={'A01':'README.md','A06':'LICENSE','A07':'CHANGELOG.md','A08':'VERSION','A10':'.github/workflows/','A12':'.gitignore','A13':'.editorconfig','A14':'CONTRIBUTING.md','A15':'CODE_OF_CONDUCT.md','A16':'SECURITY.md','A17':'SUPPORT.md','A18':'.github/ISSUE_TEMPLATE/','A20':'docs/','A21':'docs/adr/','A22':'CITATION.cff','A29':'ROADMAP.md','A32':'AGENTS.md','A39':'THIRD_PARTY_NOTICES.md','A43':'examples/','B04':'CLAIMS.md','B32':'PREREGISTRATION.md','B41':'LIMITATIONS.md','B42':'FALSIFIABILITY.md','B43':'REPLICATION.md'}
 for r in rows:
  k=r['id'];r['edition'],r['observation']=items[k];f=files.get(k,'');r['sample path']=f
  for rep,fs in paths.items():r[rep]=('present' if (f in fs or (f.endswith('/') and any(p.startswith(f) for p in fs))) else 'absent') if f else 'untested'
 table('checklist',rows)
 return rows
if __name__=='__main__':build_checks()
