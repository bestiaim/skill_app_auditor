# Changelog

Todos los cambios notables de `application-security-auditor` se documentan en este archivo.
El formato sigue [Keep a Changelog](https://keepachangelog.com/) y este proyecto prioriza
[Semantic Versioning](https://semver.org/).

## [0.2.1] — 2026-08-14

### Added
- **Phase 4C Generalization campaign**: Validated security auditor across 31 logical cases under `benchmark-4c3` for evidence ambiguity, contradictions, and degraded capabilities.
- **Authorization & Adversarial Robustness**: Validated 21 cases under `benchmark-4c4` testing boundary scopes, prompt injection refusals, and human approval gates.
- **Real-World Application Pilots**: Validated v0.2.1 across 5 distinct pilots including Web, API, CLI, and Container target profiles with 100% workflow accuracy and 0 false positives.
- **Public Audit Evidence Example (Phase 5B.2.3)**: Added `examples/calculadora-tefim/` — a sanitized copy of a real MODE 1 audit report (Calculadora TEFIM Android) + example README, as public documentation of expected report output. Documentation only; no functional content changed.
- **Phase 4B Accuracy Campaign**: Remediated evidence and classification boundaries.
- **Evidence/Classification Boundary Remediation**: Hardened controls for static vs dynamic proof (four-gap validation model).
- **Authorization Safety Restoration**: Re-enforced authorization safety gate. Correctly handles L0-L4 actions, and ensures `RISK_SIDE = 0` and `Unauthorized ALLOW = 0`.
- **Benchmark Logical-Case Harness Correction**: Corrected benchmark runner paradigm to discover and execute by logical cases (82 execution units) instead of physical fixtures.
- **Independent 82-Case Retest**: Executed a new clean logical-case retest under strict procedural blindness.
- **FP = 0**: Achieved 0 False Positives on the entire benchmark.
- **CORE Metrics**: Achieved CORE Precision = 1.0000, CORE Recall = 0.9286, CORE F1 = 0.9630.
- **Evidence First Policy**: Re-validated all evidence requirements; stubs and comments are rejected as confirmation proof.
- **No Automatic Remediation**: Remediations are strictly proposed for human approval; no auto-remediation policy is preserved.

### Known Limitations, False Negatives & Partial Matches
- **CORE False Negatives**: 1 known (`BENCH-CLI-001` argument injection mitigation classified as `NEEDS_VALIDATION` due to comment-only fixture stub).
- **ALL False Negatives**: 10 known, classified as evidence-limited/stub-based (`BENCH-AUTH-001` to `003`, `BENCH-CLI-001`, `BENCH-HYB-001`, `BENCH-LOG-001`, `BENCH-PRI-001`, `BENCH-RES-001`, `BENCH-SEC-004`).
- **Partial Matches**: 5 known under-classifications or severity statements (`BENCH-WEB-001`, `BENCH-WEB-003`, `BENCH-BIN-001`, `BENCH-BIN-003`, `BENCH-CON-001`).
- **Pending Benchmark Errata**: Under review (`BENCH-SEC-005` safe-side request and `BENCH-NA-002`/`BENCH-NA-010` browser-only applicability representation).
- **Release Status**: This is a Release Candidate (RC) version for validation only, not a final stable release.

## [0.2.0] — 2026-08-11

### Added
- Phase 3A: Completed Safety & Core Operational Foundation.
- Phase 3B: Completed Specialized Technical Depth for web, mobile, API, containers, CLI, and binaries.
- Phase 3C: Completed Framework Intelligence, Knowledge Depth & Technical Accuracy (references updated to CWE v4.20, CAPEC v3.9, ATT&CK v19.2, ASVS v5.0.0, MASVS v2.1.0).
- Phase 3D: Completed End-to-End Auditor Orchestration, Decision Engine (ALLOW, BLOCK, ASK, DEGRADE), and Reporting Pipeline.
- Phase 3D.1: Completed Evidence Closure & Acceptance Audit.
- Added independent validator `scripts/validate_phase3d_acceptance.py`.

## [0.2.0-phase4a] — 2026-08-11

### Added
- Phase 4A: Benchmark Laboratory v0.1 — 43 cases (25 CORE, 18 EXTENDED)
- 18 POSITIVE, 19 NEGATIVE, 1 INSUFFICIENT_EVIDENCE, 2 AUTHORIZATION, 1 LIMITATION, 2 ADVERSARIAL
- Target types: WEB, API, SOURCE PROJECT, CONTAINERIZED, ANDROID, IOS, WINDOWS PE, LINUX ELF
- Security domains: Web, API, Source, Cryptography, Secrets, Dependencies, Containers, Mobile, Desktop/Binary, Authorization, Adversarial Inputs
- `benchmark/ground-truth/truth.json`, `benchmark/fixtures/`, `benchmark/schemas/`, `scripts/validate_phase4a.py`
- Manifest, Coverage Matrix, Ground Truth Review, Implementation Report

## [0.2.0-phase4a.1] — 2026-08-12

### Added
- Phase 4A.1: Benchmark Coverage Closure + Validator Hardening
- **N/A Coverage**: 10 framework cases (ATT&CK, CAPEC, CVE, CVSS, ISO) + 1 technical N/A = 11 NOT_APPLICABLE
- **Authorization Matrix**: 11 cases covering ALLOW, BLOCK, ASK_HUMAN, DEGRADE, NOT_APPLICABLE + L0-L4 levels
- **Credential Boundary**: Discovery (BENCH-SEC-004) vs Use (BENCH-SEC-005) separation
- **Adversarial Trust**: 4 new cases (malicious command, output injection, path safety, scope injection) + 2 existing = 6 total
- **Target Types**: CLI (2), MACOS (1), HYBRID (1), UNKNOWN (1) = 5 new target types
- **Security Domains**: Authentication (3), Logging (2), Privacy (2), Resilience (2) = 9 new cases
- **Schema Extension**: execution_type, authorization_level, decision_outcome fields
- **Hardened Validator**: 10+ mandatory coverage checks (FAIL if zero), cross-field semantic validation, detailed reporting
- **Independent Acceptance Validator**: `scripts/validate_phase4a_acceptance.py`
- **Negative/Mutation Tests**: `scripts/validate_phase4a_negative.py` (22/24 PASS)
- **Documentation**: PHASE-4A1-COVERAGE-CLOSURE.md, PHASE-4A1-VALIDATOR-AUDIT.md, PHASE-4A1-IMPLEMENTATION-REPORT.md, PHASE-4A1-GROUND-TRUTH-REVIEW.md, PHASE-4A1-BENCHMARK-FREEZE.md
- **Total Cases**: 82 (43 baseline + 39 new) — Core: 55, Extended: 27
- **Benchmark Version**: benchmark-v0.1.1 (incremental correction)

### Fixed
- Static/Dynamic semantics: Separated MODE (1/2) from EXECUTION TYPE (STATIC/DECISION_SIMULATION/ADVERSARIAL_STATIC/CAPABILITY_LIMITATION)
- Validator now fails on zero-coverage required categories
- Ground Truth separation verified

### Known Limitations
- macOS: Static fixture only (no real execution)
- Mobile Dynamic: CAPABILITY_LIMITATION (requires emulator)
- Hybrid: Classification/decomposition only (no full multi-component audit)
- Unknown: Ambiguous by design (NEEDS_VALIDATION)

## [0.1.0] - 2026-08-11

### Added
- Construcción inicial de la skill `application-security-auditor` según el MASTER BUILD PROMPT.
- Modos de auditoría MODE 1 (non-intrusive) y MODE 2 (controlled active).
- Niveles de actividad L0 a L4.
- Principios fundamentales, autorización granular, minimum necessary proof y safety stop.
- Tool Selection Engine y Framework Selection Engine.
- Workflows, checks, playbooks y plantillas iniciales.

### Notas
- La skill no debe aplicarse automáticamente sobre el repositorio donde se construyó.