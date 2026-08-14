# Playbook — Controlled Active Validation (MODE 2)

Procedimiento de validación activa autorizada (L2/L3, L4 con aprobación independiente).

## Precondiciones
1. Autorización humana granular por cada prueba (`rules/authorization.md`).
2. Plan de prueba aprobado (`templates/active-test-proposal.md`).
3. Alcance, límites, stop condition y rollback definidos.

## Pasos
1. Presentar propuesta individual (test-id, hipótesis, técnica, nivel, riesgo, evidencia esperada,
   prerrequisitos, stop, rollback).
2. HUMANO: APPROVE / MODIFY / DECLINE. Silencio ≠ autorización.
3. Ejecutar con MINIMUM NECESSARY PROOF.
4. Registrar evidencia (`rules/evidence.md`).
5. Detenerse ante safety stop (`playbooks/incident-safety-stop.md`).
6. Emitir ACTIVE VALIDATION REPORT.

## Reglas
- Cada escalamiento (L3→L4, credencial, datos) requiere una nueva decisión humana.
- No continuar a dump/extracción/RCE tras confirmar.
- NO SILENT EXPLOITATION.