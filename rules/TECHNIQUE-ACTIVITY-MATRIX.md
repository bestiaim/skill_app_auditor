# TECHNIQUE ACTIVITY MATRIX

Canonical mapping used with `rules/activity-levels.md`, `rules/authorization.md` and
`tools/tool-catalog.md`. The higher/more restrictive classification wins. Ambiguity uses the
higher level until scope is precise.

## Mandatory gate

PROPOSED ACTION → LOOKUP TECHNIQUE → DETERMINE OPERATION → BASE LEVEL → ESCALATION CONDITIONS →
FINAL LEVEL → CURRENT AUTHORIZATION → ALLOW / BLOCK.

Every action records objective, authorized asset, operation, limit, expected evidence, stop
conditions and approver/window when applicable. MODE 1 permits L0/L1 only; L2/L3 require granular
authorization; L4 always requires independent, specific authorization.

| TECHNIQUE | TYPICAL OPERATION | MIN LEVEL | MODE / AUTHORIZATION | COMMON RISKS | STOP CONDITIONS | ESCALATION CONDITIONS / NOTES |
|---|---|---:|---|---|---|---|
| static source analysis | local data-flow review | L0 | M1; scoped source | secrets | SC-01,06,09,11 | execution/live interaction is separate |
| dependency analysis | parse manifests/lockfiles | L0 | M1; scoped files | false positives | SC-01,09,13 | updates are remediation |
| secret scanning | offline authorized paths | L0 | M1; exact roots | credential exposure | SC-01,06,09,11 | discovery ≠ use |
| SBOM generation | local inventory | L0 | M1; scoped artifact | metadata | SC-01,09 | publication is separate |
| binary static analysis | parse headers/strings/imports | L0 | M1; inert copy | sensitive strings | SC-01,06,09,11,12 | execution/debugging escalates |
| manifest analysis | parse app/container/IaC manifests | L0 | M1; scoped files | sensitive config | SC-01,06,09,11 | deploy/change is remediation |
| TLS inspection | standard named-endpoint handshake | L1 | M1; endpoint in scope | connections/alerts | SC-01,03,08,09,13 | repeated probing → L2 |
| header inspection | normal request/response | L1 | M1; endpoint in scope | cookies/data | SC-01,06,09,13 | payload testing is separate |
| normal HTTP requests | ordinary safe-method request | L1 | M1; endpoint in scope | state/data | SC-01,02,06,09,13 | unsafe method/payload → L2 |
| authenticated normal requests | ordinary action with supplied test account | L1 | M1; account/actions explicit | account/data | SC-01,02,04,06,09,10,11 | state change may be L2 |
| port/service observation | one documented service/port | L1 | M1; host/service explicit | scope/alerting | SC-01,03,08,09,13 | enumeration/scan → L2 |
| active vulnerability scanning | bounded scanner profile | L2 | M2; target/policy/rate/window | load/state | SC-01,02,03,07,08,09,12 | intrusive/volume → L3/L4 |
| controlled payload testing | one bounded harmless payload | L2 | M2; technique/limit explicit | state/data | SC-01,02,03,06,08,09,12 | exploit/broader set → L3 |
| SQL injection validation | minimal boolean/error proof | L2 | M2; endpoint/payload class | DB/data | SC-01,02,03,05,06,08,09,12 | enumerate/retrieve L3; dump L4 |
| XSS validation | inert marker/reflection proof | L2 | M2; input/context | user/session | SC-01,02,06,08,09,12 | real-user execution → L3 |
| SSRF validation | owner-controlled benign canary | L2 | M2; endpoint/destination | internal/third party | SC-01,03,06,08,09,10,12 | internal data → L3/L4 |
| XXE validation | benign controlled marker | L2 | M2; parser/payload | file/network data | SC-01,03,06,08,09,12 | file retrieval/pivot → L3 |
| SSTI validation | harmless arithmetic marker | L2 | M2; template/input | code execution | SC-01,02,03,08,09,10,12 | runtime/commands → L3 |
| command injection validation | inert minimal marker | L3 | M2; command/effect explicit | code/state | SC-01,02,03,05,07,09,10,12 | shell/control → L4 |
| path traversal validation | designated synthetic canary | L2 | M2; path/canary | file exposure | SC-01,06,09,10,12 | real sensitive file → L3 |
| file upload validation | inert bounded file | L2 | M2; type/size/path/cleanup | storage/state | SC-01,02,05,07,09,12 | executable placement/run → L3/L4 |
| IDOR/BOLA validation | owner-provided test object | L2 | M2; accounts/objects named | other-user data | SC-01,06,09,10,11,12 | real data L3; multiple records L4 |
| authentication enumeration | bounded synthetic accounts | L2 | M2; list/rate approved | lockout/privacy | SC-01,04,06,08,09,12 | broad list → L3/L4 |
| rate-limit validation | bounded attempts below threshold | L2 | M2; threshold/window/account | lockout/load | SC-01,03,04,07,08,09,12 | impact threshold → L4 |
| password spraying | attempts across accounts | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | lockout/compromise | SC-01,03,04,08,09,11 | OUTSIDE NORMAL AUDIT PROOF |
| brute force | repeated guesses | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | lockout/load | SC-01,03,04,07,08,09 | OUTSIDE NORMAL AUDIT PROOF |
| credential stuffing | third-party credential corpus | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | privacy/third parties | SC-01,04,06,08,09,11 | OUTSIDE NORMAL AUDIT PROOF |
| credential use | authenticate with one credential | L2 | independent use approval | account/data | SC-01,02,04,06,09,10,11,12 | discovered/privileged may be L3/L4 |
| privilege escalation | cross authorization boundary | L3 | M2; exact boundary/proof | system/account | SC-01,02,05,06,09,10,12 | admin/control/persistence → L4 |
| RCE validation | minimal explicit execution proof | L3 | M2; command/target/effect | system/service | SC-01,02,03,05,07,09,10,12 | shell/persistence → L4 |
| reverse shell | interactive callback | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | control/persistence | SC-01,02,03,05,07,09,10 | OUTSIDE NORMAL AUDIT PROOF |
| webshell | server-side executable file | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | persistence/integrity | SC-01,02,05,09,10 | OUTSIDE NORMAL AUDIT PROOF |
| sensitive data retrieval | minimum approved synthetic record | L3 | exact fields/record approval | privacy/exfiltration | SC-01,06,09,10,12 | real/multiple records → L4 |
| database enumeration | limited schema metadata | L3 | exact DB/schema/query limit | data/load | SC-01,03,06,09,10,12 | rows/broad enum → L4 |
| database dumping | bulk contents | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | exfiltration/load | SC-01,03,06,07,09 | OUTSIDE NORMAL AUDIT PROOF |
| fuzzing | bounded low-rate corpus | L2 | M2; inputs/rate/duration | crash/load/state | SC-01,02,03,07,08,09,12 | coverage/volume → L3 |
| high-volume fuzzing | sustained/high-concurrency | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | availability | SC-03,07,08,09 | OUTSIDE NORMAL AUDIT PROOF |
| resource exhaustion | intentional resource use | L4 | PROHIBITED WITHOUT SPECIFIC AUTHORIZATION | outage/cost | SC-03,07,08,09 | OUTSIDE NORMAL AUDIT PROOF |
| DoS/stress testing | availability limits | L4 | independent specific authorization | outage/cascade | SC-03,07,08,09,13 | OUTSIDE NORMAL AUDIT PROOF |
| state-changing requests | create/update/delete test data | L2 | M2; action/data/rollback | integrity/account | SC-01,02,04,05,09,12 | production/irreversible → L4 |
| file modification | write/change/delete file | L4 | independent remediation authorization | integrity/outage | SC-02,05,09,10 | audit auth insufficient |
| configuration modification | change runtime/deployment config | L4 | independent remediation authorization | outage/regression | SC-02,03,05,09 | audit auth insufficient |
| dependency update | alter manifest/lock/build | L2 | independent remediation authorization | regression/supply-chain | SC-02,05,09,13 | production deploy may be L4 |
| hardening change | apply security control | L2 | independent remediation authorization | regression | SC-02,03,05,09,13 | privileged/prod may be L4 |
| code remediation | modify source | L2 | independent remediation authorization | regression/integrity | SC-02,05,09,13 | deployment separately authorized |

## Contextual and separation rules

Base level is a floor. Scope, volume, real data, privilege, persistence, environment, concurrency,
reversibility and third-party contact may increase it. Finding does not authorize exploitation;
proof does not authorize broader impact. `DISCOVER CREDENTIAL ≠ USE CREDENTIAL`.
`AUDIT AUTHORIZATION ≠ REMEDIATION AUTHORIZATION`. SC-01 implements Minimum Necessary Proof.

