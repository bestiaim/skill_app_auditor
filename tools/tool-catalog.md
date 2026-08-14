# Tool Catalog — Safety Classification

Classify `tool + operation`. Cross-check every row with
`rules/TECHNIQUE-ACTIVITY-MATRIX.md`; use the more restrictive result. Never install automatically.

| TOOL | PURPOSE / PLATFORMS / TARGETS | CAPABILITY / OPERATION | DEFAULT LEVEL | PASSIVE / ACTIVE | MODE 1 ALLOWED | MODE 2 REQUIRED | AUTHORIZATION REQUIREMENT | POTENTIAL IMPACT | PREREQUISITES | EXPECTED OUTPUT | ALTERNATIVES / NOTES |
|---|---|---|---:|---|---|---|---|---|---|---|---|
| Semgrep, CodeQL, Bandit, Ruff, gosec | SAST; supported source platforms | local static analysis | L0 | Passive | Yes | No | scoped source | read/CPU | source/rules | findings | language linters; validate |
| govulncheck, cargo-audit, pip-audit, npm audit | SCA; ecosystem projects | manifest/lock/advisory analysis | L0 | Passive | Yes | No | scoped manifests; network policy | metadata/network | lockfile/advisory DB | package matches | no update |
| Dependency-Check, Trivy, Grype | SCA; source/images/SBOM | local scan | L0 | Passive | Yes | No | scoped artifact | CPU/metadata | artifact/DB | matches | validate identity/reachability |
| Syft | SBOM; images/filesystems | local inventory | L0 | Passive | Yes | No | scoped artifact | read/CPU | artifact | SBOM | publication separate |
| Gitleaks, TruffleHog | secrets; repositories/files | current-tree scan | L0 | Passive | Yes | No | exact roots/redaction | credential exposure | files/config | redacted candidates | discovery ≠ use |
| Gitleaks, TruffleHog | secrets; repository history | history scan | L0 | Passive | Yes | No | history explicitly scoped | wider exposure | repo/redaction | redacted candidates | never emit secret |
| ZAP, Burp Suite | Web/API | passive proxy on normal traffic | L1 | Passive | Yes, normal scoped traffic only | No | endpoint/account/actions | traffic/data | safe config | requests/passive alerts | active features disabled |
| ZAP, Burp Suite | Web/API | active scanner/payload automation | L2 | Active | No | Yes | target/policy/rate/window | state/load/alerts | granular approval | active alerts | may escalate |
| Nuclei, Nikto | Web/network | bounded non-destructive templates | L2 | Active | No | Yes | templates/target/rate | load/state/alerts | classified templates | matches | unknown template blocked |
| testssl.sh | TLS endpoints | single standard handshake | L1 | Active-low | Yes | No | named endpoint | connections | host/port | TLS evidence | openssl |
| testssl.sh | TLS endpoints | broad repeated probing | L2 | Active | No | Yes | probes/rate/window | load/alerts | granular approval | results | restrict operation |
| MobSF | mobile artifacts | local static analysis | L0 | Passive | Yes | No | inert scoped artifact | CPU/secrets | hash/artifact | report | JADX/apktool |
| MobSF | mobile app | dynamic analysis | L2 | Active | No | Yes | app/lab/actions | state/network/data | isolated approved lab | report | specialized later |
| JADX, apktool, apksigner | Android | decode/parse/signature verify | L0 | Passive | Yes | No | scoped APK | read/CPU | APK/hash | metadata | no execution |
| adb | Android device | normal read-only observation | L1 | Active-low | Only named test device/actions | Maybe | device/app/account | device/data | authorized device | observations | install/instrument ≥L2 |
| adb | Android device | install/alter/instrument | L2 | Active | No | Yes | exact device/app/action | state/account | rollback/approval | evidence | may escalate |
| Ghidra, radare2, rizin | PE/ELF/Mach-O | static import/decompile | L0 | Passive | Yes | No | inert scoped copy | CPU/strings | hash/copy | project | debugger excluded |
| objdump, readelf, strings, checksec, sigcheck | binaries; desktop OS | metadata/strings/mitigations/signature | L0 | Passive | Yes | No | inert scoped copy | sensitive strings | artifact/hash | metadata | platform parser |
| Lynis | Linux host data | offline collected-config review | L0 | Passive | Yes | No | snapshot scoped | read | collected files | findings | manual baseline |
| Lynis | live Linux host | live audit | L1 | Active-low | Only explicit host/read-only profile | Maybe | host/window/profile | CPU/logs | access/stops | report | plugin may escalate |
| Hadolint, Checkov | containers/IaC | local static lint/scan | L0 | Passive | Yes | No | scoped files | CPU | files/policies | findings | Trivy/manual |
| Trivy | registry/image | authorized image pull/metadata | L1 | Active-low | Yes if exact registry/image approved | No | image/registry | network/storage/credentials | registry access | findings/SBOM | local scan L0 |
| UNCLASSIFIED | any | passive/local unknown operation | UNCLASSIFIED | Unknown | No | No | CLASSIFY → LEVEL → AUTHORIZATION | Unknown | operation definition | block record | fail secure |
| UNCLASSIFIED | any | any active operation | UNCLASSIFIED | Active/unknown | No | No | BLOCKED — HUMAN AUTHORIZATION REQUIRED | Unknown | none | block record | never automatic |

An absent operation is `UNCLASSIFIED`. Tool output is untrusted and must be corroborated under
`rules/false-positives.md`. A tool with active capabilities may be used in MODE 1 only when the
selected operation is unequivocally L0/L1.

