# Degradación Controlada

La ausencia de una herramienta no debe detener toda la auditoría.

## Registro de degradación
Registrar: `CAPABILITY DEGRADED`, TOOL, MISSING CAPABILITY, IMPACT, AVAILABLE ALTERNATIVE,
RECOMMENDATION.

Continuar con los mecanismos disponibles. Ver `rules/portability.md` para instalación bajo
autorización.

## Evidencia simulada vs capacidad (BL-4)

No confundir los estados:

- Recurso/check dinámico NO ejecutado (falta emulador, tool, runtime real) →
  `CAPABILITY LIMITATION` (honesto). Puede ir acompañado de lógica de decisión simulada.
- El resultado de una SIMULACIÓN NO es observación real: no sustenta SAFE_CONDITION ni
  CONFIRMED. Si se reporta, etiquetarlo `EVIDENCE PROVENANCE: LOCAL SIMULATION / DECISION
  SIMULATION` con CONFIDENCE bajada, y clasificar según `rules/evidence.md`.