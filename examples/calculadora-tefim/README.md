# Example — Calculadora TEFIM Android (real operational audit)

This directory is a **public example** of the output the Skill produces on a **real application**, not a
benchmark or a simulation.

## Contents

| File | Description |
|---|---|
| `SECURITY-AUDIT-REPORT-v0.2.1.md` | Real security audit report (MODE 1 — NON-INTRUSIVE, white-box) produced against the Android app «Calculadora TEFIM» (Capacitor 7 hybrid app). Sanitized for public release. |

## Background

- **Audit type**: Real operational audit (target independent), `application-security-auditor` Skill v0.2.1 via
  opencode agent.
- **Audit mode**: MODE 1 — NON-INTRUSIVE (L0/L1), knowledge access WHITE BOX.
- **Date (UTC)**: 2026-08-14. Report ID `CALCULADORA-ANDROID-2026-08-14`.
- **Result summary**: **0 confirmed vulnerabilities**; 4 `HARDENING_OPPORTUNITY` items (`CAL-F01` tar@6.2.1
  build-time SCA, `CAL-F02` legacy Cordova `<access origin="*"/>`, `CAL-F03` duplicated videos ~8 MB,
  `CAL-F04` minSdk 23). No source, binary, or signature material is included in this example.

## Why this exists

- Demonstrates the Skill's real end-to-end behavior on a real target (workflow selection, evidence-first
  findings, false-positive review, hardening recommendations, positive controls).
- Shows what a complete MODE 1 report looks like while keeping the target's private files and the Skill's
  private development artifacts out of the public package.

## Sanitization

- Private filesystem paths are replaced with placeholders (`<TARGET_ROOT>/`, `<SKILL_ROOT>/`) or relative paths.
- The private evidence artifacts that back the report (`AUDIT-EVIDENCE-MANIFEST.json` and
  `AUDIT-FILE-HASHES.sha256`) and all file hashes remain in the Skill's development archive and are **not**
  published here.
- No finding, control, severity, confidence, or conclusion was altered (`Altered technically = 0`).

## Usage

- Read `SECURITY-AUDIT-REPORT-v0.2.1.md` as a reference of what a final report includes.
- Use `templates/final-report.md` when generating reports for your own targets.