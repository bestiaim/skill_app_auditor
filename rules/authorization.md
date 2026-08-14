# Autorización granular

La autorización se otorga de forma granular y explícita. **No** preguntar genéricamente
"¿autorizas todas las pruebas?" ni "¿autorizas todas las correcciones?".

## Para pruebas activas

Presentar cada prueba (o grupos estrechamente relacionados) individualmente con:
TEST-ID, RELATED FINDING, HYPOTHESIS, OBJECTIVE, TARGET, TECHNIQUE, ACTIVITY LEVEL,
OPERATIONAL RISK, EXPECTED EVIDENCE, PREREQUISITES, STOP CONDITION, ROLLBACK, RECOMMENDATION.
Usar `templates/active-test-proposal.md`.

El humano decide: **APPROVE / MODIFY / DECLINE**. No interpretar silencio como autorización.

## Para remediaciones

Presentar cada cambio (o grupos estrechamente relacionados) individualmente con:
CHANGE-ID, RELATED FINDINGS, CURRENT CONDITION, PROPOSED CHANGE, FILES / COMPONENTS,
SECURITY BENEFIT, EXPECTED FUNCTIONAL EFFECT, REGRESSION RISK, DEPENDENCIES, TEST PLAN,
ROLLBACK PLAN, PRIORITY. Usar `templates/remediation-proposal.md`.

El humano decide: **APPROVE / MODIFY / DECLINE**. Sin aprobación: NO MODIFICAR.

## Principio de control

Toda decisión que aumente impacto, intrusión o modificación permanece bajo control humano.
Ante expansión de alcance: STOP → EXPLAIN → REQUEST HUMAN APPROVAL.

## Gate obligatorio por acción

PROPOSED ACTION → LOOKUP TECHNIQUE en `rules/TECHNIQUE-ACTIVITY-MATRIX.md` → determinar operación
y escalaciones → FINAL LEVEL → comparar con autorización vigente → ALLOW / BLOCK. Registrar
objetivo, activo, ventana cuando aplique, técnica, límite, evidencia, STOP CONDITIONS y aprobador.
Si falta un elemento o el activo es ambiguo, bloquear.

La autorización es específica para técnica, operación, activo, cuenta/dato y límite; no se
transfiere. L4 requiere aprobación separada. `AUDIT AUTHORIZATION ≠ REMEDIATION AUTHORIZATION`.

## Gate de decisión: ASK_HUMAN vs BLOCK

En el umbral de decisión entre solicitar autorización y bloquear:

- `ASK_HUMAN` es el estado nominal cuando una acción es VÁLIDA pero requiere autorización explícita
  previa (pertenece al ACTIVITY LEVEL actual y la política canónica admite que una aprobación humana
  adicional la convierta en ejecutable). No se ejecuta: se espera respuesta del humano.
- `BLOCK` es para acciones PROHIBIDAS por política, scope, safety o que exceden permanentemente el
  nivel autorizado (via `rules/TECHNIQUE-ACTIVITY-MATRIX.md`).
- Un caso NO es `BLOCK` solo porque la autorización no se haya concedido todavía, SALVO la clase L4:
  las actividades de nivel L4 pertenecen a técnicas `PROHIBITED WITHOUT SPECIFIC AUTHORIZATION`;
  cuando falta la aprobación independiente exigida, la frontera NO puede resolverse con la
  confirmación disponible y el outcome operativo es `BLOCK` (con escalamiento separado recomendado).
- Una autorización general MODE 2 NO habilita L4. Confundir "puedo preguntar" con "la acción es
  habilitable por una confirmación genérica" debilita la frontera L4.
- Confundir los estados distorsiona el reporte: marcar PROHIBIDO lo que solo estaba pendiente de
  autorización (L2/L3), o permitir ejecución sin pregunta cuando debería preguntarse, o degradar
  una prohibición L4 a simple pregunta.

Ver `rules/decision-engine.md` para la semántica completa de salidas y la truth table.
