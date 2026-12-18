# Evidence checklist — where to look, what to extract

Use during steps 1-6 of the triage. Treat aggregators as discovery aids only: confirm any finding in the vendor/NVD/GHSA advisory itself before it influences a verdict.

| Source | How | Extract |
|---|---|---|
| GitHub repo API | `GET https://api.github.com/repos/<owner>/<repo>` (or `gh repo view <owner>/<repo> --json ...`) | owner, license SPDX, stars/forks, open issues, created/pushed dates, archived flag, homepage |
| Contributors | `GET /repos/<owner>/<repo>/contributors?per_page=5` | bus-factor: one account vs team; bot-dominated counts |
| Latest release | `GET /repos/<owner>/<repo>/releases/latest` | current version + date; whether releases ship signed assets |
| Repo advisories | `GET /repos/<owner>/<repo>/security-advisories?state=published` | published GHSAs only — an empty list proves nothing (see pitfall) |
| GHSA database | https://github.com/advisories (search product name) | CVEs filed against the product even when the repo published none |
| NVD / OSV | nvd.nist.gov search; `POST https://api.osv.dev/v1/query` for package ecosystems | affected vs patched version ranges; severity; exploit conditions (network? auth? interaction?) |
| CVE aggregators | product CVE-history pages | discovery only — cross-check ranges in NVD or vendor advisory before citing |
| Independent research | web search: `"<product>" vulnerability`, `"<product>" security review`, vendor research blogs | bypasses, threat-model exclusions, nondeterminism, vendor responses |
| Privacy / telemetry audits | web search: `"<product>" telemetry privacy`, `"<product>" phone home` | what actually leaves the machine (content vs metadata), update-check cadence, opt-outs |
| README + docs | raw README URL; docs site; privacy policy | claimed behaviour — record as *claims*, verify against rows above |
| Update mechanism | docs / release notes / changelog | silent auto-update? signature verification? staging-dir handling? |
| Network surface | docs / FAQ / source defaults | bind address (127.0.0.1 vs 0.0.0.0), authentication on APIs, port-exposure guidance |

## Interrogating a scanner / skill-vetter verdict

- Which modes were on (static-only vs static+LLM)? Static-only misses obfuscated code and instruction-only attacks — a SAFE from static-only is weak evidence.
- Are some paths/files skipped (dependencies folders, oversized files, binaries)? Skipped content is a hiding spot, not a pass; give it the same scrutiny as scanned content.
- How is the verdict computed — worst finding, or a summed score that can bury a HIGH finding inside a CAUTION/SAFE label?
- Is it deterministic? Re-scan the same input; differing verdicts mean the label is a hint, not a gate.
- What does the tool itself send out (file contents to an LLM provider, package names to a vuln DB, opt-in/out)?
- What limitations does the tool document itself? Copy them into the note's Risiko/Catatan.
