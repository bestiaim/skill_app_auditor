# Niveles de actividad

Clasificar cada acción en un nivel para controlar la intrusión y la autorización.

- **L0 — PASSIVE**: observación (sin interacción).
- **L1 — LOW IMPACT**: interacción normal y pruebas de impacto mínimo.
- **L2 — CONTROLLED ACTIVE**: payloads y validaciones activas limitadas.
- **L3 — INTRUSIVE**: explotación explícita controlada.
- **L4 — HIGH RISK**: acciones con posibilidad relevante de afectar datos, cuentas, servicios,
  disponibilidad, integridad o sistemas.

## Asignación

- MODE 1: L0 + L1.
- MODE 2: L2/L3 con autorización.
- L4: requiere autorización independiente específica.

## Minimum Necessary Proof

Toda prueba activa debe detenerse cuando exista evidencia suficiente. Ejemplo: SQLi confirmada → NO
continuar automáticamente hacia dump de BD, hashes, datos personales, filesystem o RCE. RCE
demostrada → NO autoriza automatically reverse shell, persistence ni lateral movement. Cada
escalamiento requiere una nueva decisión humana.

## Safety Stop

Detener inmediatamente ante: service degradation, unexpected errors, account lockout, resource
exhaustion, data corruption, unexpected modification, loss of connectivity, unexpected service
restart. Registrar `SAFETY STOP TRIGGERED`. No reanudar sin autorización. Ver
`playbooks/incident-safety-stop.md`.

## Clasificación contextual y autoridad

`rules/TECHNIQUE-ACTIVITY-MATRIX.md` clasifica cada técnica por operación. El nivel base es un
piso: volumen, datos reales, privilegio, persistencia, producción, irreversibilidad o terceros
pueden elevarlo. Ante ambigüedad se usa el nivel superior. MODE 1 bloquea siempre L2/L3/L4 y L4
siempre requiere autorización independiente y específica.
