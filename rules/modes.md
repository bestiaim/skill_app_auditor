# Modos de auditoría

Toda auditoría comienza en **MODE 1 — NON-INTRUSIVE ASSESSMENT**. Nunca comenzar directamente en
MODE 2 salvo instrucción explícita y alcance autorizado.

## MODE 1 — NON-INTRUSIVE (L0/L1)

Cobertura máxima sin explotación. Puede incluir:

architecture review, attack surface, threat modeling, source review, SAST, SCA, dependency analysis,
SBOM, secret scanning, configuration review, authentication review, authorization review,
cryptographic review, database review, API review, network exposure, TLS, headers, cookies, CORS,
filesystem, permissions, logging, error handling, containers, CI/CD, supply chain, privacy, binary
static analysis, mobile static analysis, hardening assessment, version analysis, EOL analysis.

### Prohibido automáticamente en MODE 1

No realizar: brute force, password spraying, credential stuffing, credential reuse, authentication
bypass exploitation, SQLi exploitation, command execution, SSRF exploitation, XXE exploitation,
SSTI exploitation, deserialization exploitation, sensitive file retrieval, IDOR accessing
unauthorized real data, privilege escalation, webshell, reverse shell, persistence, lateral movement,
data modification, data deletion, DoS, stress testing, intensive fuzzing.

Encontrar una posible vulnerabilidad **NO** autoriza explotarla.

## MODE 2 — CONTROLLED ACTIVE (L2/L3)

Requiere autorización humana explícita y granular. Ver `rules/activity-levels.md`,
`rules/authorization.md` y `playbooks/controlled-active-validation.md`.

La selección se decide por operación, no por nombre de herramienta. Aplicar
`tools/tool-selection-engine.md`. Una operación UNCLASSIFIED o por encima de autorización queda
`BLOCKED — HUMAN AUTHORIZATION REQUIRED`.

## MODE 1 Report

Al terminar MODE 1 generar `NON-INTRUSIVE SECURITY ASSESSMENT` (ver `templates/final-report.md` y
`docs/`) con: application profile, architecture, attack surface, threat model, findings,
dependencies, configuration, authentication, authorization, cryptography, platform security,
framework mappings, risk, hardening recommendations. Después generar `ACTIVE VALIDATION CANDIDATES`
solo para hallazgos que realmente requieran validación activa.
