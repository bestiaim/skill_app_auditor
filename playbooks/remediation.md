# Playbook — Remediation

Solo permitido bajo aprobación humana explícita. Nunca AUTO-REMEDIATE.

`AUDIT AUTHORIZATION ≠ REMEDIATION AUTHORIZATION`. Clasificar el cambio mediante
`rules/TECHNIQUE-ACTIVITY-MATRIX.md`. La aprobación de auditoría no habilita code modification,
dependency update, configuration change, hardening ni secret rotation.

## Pasos
1. Generar REMEDIATION PLAN / HARDENING PLAN (recomendaciones; NO implementar).
2. Presentar cada cambio con `templates/remediation-proposal.md`.
3. HUMANO: APPROVE / MODIFY / DECLINE.
4. Si APPROVE: proteger (backup/branch/snapshot) cuando corresponda (`rules/backup.md`).
5. Aplicar SOLO el cambio autorizado; no ampliar alcance; no refactors innecesarios.
6. Registrar archivos modificados y resultado.
7. Si aparece la necesidad de otro cambio: DETENER, crear nueva propuesta y solicitar nueva
   autorización.

## Después
Ir a `playbooks/retest.md`.
