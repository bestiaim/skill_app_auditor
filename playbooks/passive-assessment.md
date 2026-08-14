# Playbook — Passive Assessment (MODE 1)

Procedimiento no intrusivo (L0/L1).

## Pasos
1. Environment detection y application profile.
2. Scope definido.
3. Workflow seleccionado.
4. Architecture discovery y threat model.
5. Análisis estático / configuración / dependencias / plataforma (cargar checks pertinentes).
6. Findings → framework selection → risk → attack path.
7. Generar NON-INTRUSIVE SECURITY ASSESSMENT.
8. Generar ACTIVE VALIDATION CANDIDATES solo para hallazgos que realmente lo requieran.

## Prohibido (MODE 1)
Ver `rules/modes.md` (no brute force, no explotación, etc.).

## Seguridad
- Evidencia primero (`rules/evidence.md`).
- No instalar herramientas (`rules/portability.md`).
- Credenciales redactadas (`rules/credentials.md`).
- Salida: `templates/final-report.md`.