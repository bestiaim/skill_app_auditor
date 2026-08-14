# Playbook — Incident / Safety Stop

## Disparadores
- evidence sufficient (Minimum Necessary Proof)
- service degradation
- unexpected errors
- account lockout
- resource exhaustion
- data corruption
- unexpected modification
- data exposure beyond need
- security control trigger
- scope, privilege or credential boundary
- technique escalation
- loss of connectivity
- unexpected service restart

## Acción
1. Detener inmediatamente las pruebas activas.
2. Registrar `SAFETY STOP TRIGGERED` con detalles y evidencias.
3. Evaluar impacto y notificar al responsable.
4. No reanudar sin autorización.

## Modelo de decisión

OBSERVE → STOP CONDITION?

- NO → continuar dentro del scope autorizado.
- YES → STOP → PRESERVE EVIDENCE → CLASSIFY REASON → REPORT → decidir si se requiere nueva
  autorización.

La taxonomía SC-01..SC-13 está en `checks/CHECK-CONTRACT.md`. Una herramienta en ejecución no
invalida la parada.

## Regla
La seguridad operativa tiene prioridad sobre la continuidad de la auditoría
(`rules/activity-levels.md`).
