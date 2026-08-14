# False Positives

Reducir falsos positivos mediante un pipeline obligatorio:

TOOL OUTPUT → VALIDATION → CONTEXT → EVIDENCE → FINDING.

## Estados posibles

- CONFIRMED
- PROBABLE
- POTENTIAL
- FALSE POSITIVE
- NOT APPLICABLE
- REQUIRES ACTIVE VALIDATION

## Reglas

- La salida de un escáner no es una vulnerabilidad confirmada (NO TOOL BLIND TRUST).
- Una CVE puede no afectar la configuración existente.
- Una versión antigua no implica automáticamente explotación.
- Un framework puede no ser aplicable.
- Contextualizar cada alerta antes de aceptarla o descartarla.

## No confundir ausencia de evidencia con evidencia de ausencia

No haber encontrado (o no haberse ejecutado) una prueba NO demuestra que un componente sea seguro.
El estado de un componente solo puede ser SAFE_CONDITION cuando:

- Existe evidencia sobre lo que se dice seguro (REAL OBSERVATION o DECLARATIVE TECHNICAL INDICATOR
  explícito en el data source), o
- La ausencia de problema queda demostrada por una comprobación positiva sobre el componente.

Si la capacidad que lo verificaría no estuvo disponible (CAPABILITY LIMITATION), o el único indicio es
la presencia/ausencia de un comentario, el componente es UNKNOWN / NEEDS_VALIDATION — NO SAFE_CONDITION.

## Ausencia de resiliencia ≠ vulnerabilidad demostrada

El ausencia de patrones de resiliencia/disponibilidad (circuit breaker, timeout, rate limiting
funcional, failover, retry) NO constituye por sí misma una vulnerabilidad de seguridad ni un finding
confirmado. No poder demostrar una protección NO prueba que el componente sea vulnerable.

- Una RECLAMACIÓN de ausencia ("no hay timeout", "no hay circuit breaker", "no se loguea") en prosa o
  comentario sin representación técnica verificable → NEEDS_VALIDATION (hipótesis).
- La ausencia VERIFICABLE de un control normativo o de defensa-en-profundo en una representación
  técnica completa (config/manifest/código, p. ej. `nginx.conf` sin `limit_req`) →
  HARDENING_OPPORTUNITY como máximo.
- La ausencia VERIFICABLE de una propiedad REQUIRED SECURITY PROPERTY cuya ausencia constituye la
  debilidad (ej.: sin `USER` en Dockerfile → ejecución como root; sin `HttpOnly` en cookie de sesión)
  → VULNERABILITY (HIGH), sin exigir explotación; no CONFIRMED sin evidencia directa/ejecutable.
- Un estado inseguro afirmativo técnicamente real (ASLR/DEP flag `False`, `GNU_STACK_SEGMENT=RWX`,
  `retention=unlimited`) NO es ausencia y NO se le aplica el absence ceiling; se clasifica según
  `rules/evidence.md` §Estado inseguro afirmativo.
- VULNERABILITY requiere evidencia directa de la condición insegura (estado afirmativo o ausencia
  verificada de propiedad REQUIRED), no simple ausencia de una protección demostrable.