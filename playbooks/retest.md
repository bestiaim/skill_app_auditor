# Playbook — Retest

Validar la corrección de forma independiente.

## Comprobar
- Vulnerabilidad original.
- Control de seguridad.
- Regresión funcional.
- Configuración, dependencias, tests.

## Estados
OPEN, MITIGATED, FIXED, ACCEPTED, FALSE POSITIVE, REMEDIATION FAILED, RETEST REQUIRED.

## Regla
Nunca marcar FIXED solo porque el código cambió; FIXED requiere evidencia de retest.
Trazabilidad: ORIGINAL FINDING → REMEDIATION → RETEST → FINAL STATUS
(`rules/auditor-independence.md`).