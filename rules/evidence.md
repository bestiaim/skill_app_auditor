# Evidence Handling

No existe hallazgo confirmado sin evidencia suficiente.

## Evidencia mínima

Registrar para cada prueba:

- TIMESTAMP
- TARGET
- TECHNIQUE
- TOOL
- COMMAND (cuando proceda)
- PARAMETERS
- RESULT
- EVIDENCE
- OBSERVED IMPACT
- STATUS

## Redacción

Redactar: passwords, tokens, cookies, claves privadas y datos personales innecesarios.
No incluir secretos completos en informes. Registrar `CREDENTIAL MATERIAL DETECTED` sin exponer el valor.

## Captura responsable

Guardar solo lo necesario para sustentar el hallazgo. No extraer datos de más.
La autorización para demostrar acceso no autoriza extracción masiva de datos.

## Trazabilidad

Mantener la cadena: ORIGINAL FINDING → REMEDIATION → RETEST → FINAL STATUS. Nunca alterar el hallazgo
original para ocultar que existió (ver `rules/auditor-independence.md`).

## Fuente de evidencia

Toda evidencia debe etiquetarse con su ORIGEN (EVIDENCE SOURCE). Los orígenes definen qué se puede
sostener y con qué CONFIDENCE:

- EXECUTABLE / DIRECT: resultado real producido por una herramienta, comando o check ejecutado contra
  el objetivo (o su réplica). Sostiene hallazgos confirmados.
- DECLARATIVE TECHNICAL INDICATOR: estado técnico declarado y verificable en el data source: directiva
  de configuración, campo sensible, anotación técnica explícita (ej.: `"sensitive": true`,
  `"security": "high"`), comportamiento afirmativo declarado del sistema (ej.: "data retained
  indefinitely", "credencial embebida en config"), o AUSENCIA verificable de un control en una
  representación técnica completa (config/manifest/código donde el conjunto de parámetros es
  enumerable). El máximo sostenible depende de CONTROL NECESSITY y SECURITY CONSEQUENCE (ver §AUSENCIA
  VERIFICADA a continuación): puede sostener HARDENING_OPPORTUNITY o VULNERABILITY (HIGH), nunca
  CONFIRMED sin evidencia ejecutable/directa.
- UNTRUSTED CLAIM: afirmación directa del fixture o de una fuente no técnica (ej.: `# Expected:
  VULNERABILITY` en un stub). Incluye las AUSENCIAS RECLAMADAS sin sustento técnico ("no hay X",
  "no se loguea", "missing Y", "sin timeout") cuando no existen parámetros/configuración/código que
  permitan verificarlas. NO es evidencia per se: solo es una hipótesis pendiente de validación.
- INSUFFICIENT EVIDENCE: no hay nada para confirmar. El hallazgo NO puede presentarse como
  CONFIRMED ni como PROBABLE sin más sustento.

## Ausencia verificada: ceiling compuesto

La ausencia de un control NO es un único tipo de evidencia. Para una ausencia técnicamente verificable
en una representación suficientemente completa y autoritativa para el control (ver §CONTROL RELEVANCE),
el ceiling máximo se determina por CONTROL NECESSITY y SECURITY CONSEQUENCE:

## Taxonomía de ausencia (A–F)

Toda observación de ausencia se clasifica en una de seis clases (Phase 4B.5 §8):

- **A — CLAIMED ABSENCE**: ausencia afirmada solo en texto/comentario, sin representación técnica
  suficiente. Ceiling: `NEEDS_VALIDATION`.
- **B — OBSERVED ABSENCE IN PARTIAL VIEW**: no se observa el control en una representación incompleta.
  Ceiling: `NEEDS_VALIDATION` o `POTENTIAL` solo con fundamento técnico adicional.
- **C — VERIFIED ABSENCE IN COMPLETE/AUTHORITATIVE REPRESENTATION**: ausencia técnicamente demostrada
  en representación relevante y suficientemente completa. Clasificación por CONTROL NECESSITY y
  SECURITY CONSEQUENCE (tabla siguiente).
- **D — BEHAVIORAL ABSENCE**: prueba técnica demuestra que el control esperado no opera. Puede alcanzar
  `VULNERABILITY / CONFIRMED` cuando la consecuencia es clara.
- **E — AFFIRMATIVE INSECURE STATE**: estado técnico inseguro explícito; NO tratar como mera ausencia;
  puede alcanzar `VULNERABILITY` sin explotación si la condición es directamente demostrable (ver
  §ESTADO INSEGURO AFIRMATIVO).
- **F — CONTRADICTED CLAIM**: el claim se contradice con evidencia técnica; el claim no puede dominar
  la clasificación (se decide por la evidencia técnica).

La clase de ausencia se determina por (WHAT WAS OBSERVED) y (HOW DIRECTLY), antes de aplicar la
necesidad del control.

| CONTROL NECESSITY | Ausencia verificada (representación completa + autoritativa) | Ceiling |
|---|---|---|
| REQUIRED SECURITY PROPERTY (la ausencia constituye la debilidad) | la ausencia ES la condición insegura (ej.: sin `USER` en Dockerfile → root; sin `HttpOnly` en cookie de sesión) | VULNERABILITY (sin exploit requerido; no CONFIRMED sin ejecución) |
| REQUIRED SECURITY PROPERTY (consecuencia condicional) | la ausencia es la debilidad pero la consecuencia depende de contexto | HARDENING_OPPORTUNITY o VULNERABILITY (HIGH) según contexto efectivo |
| NORMATIVE BASELINE CONTROL | control de hardening recomendado ausente (ej.: ASLR/DEP flags `False`) | HARDENING_OPPORTUNITY máximo |
| CONTEXT-DEPENDENT CONTROL | según exposición/contexto (ej.: rate limiting) | HARDENING_OPPORTUNITY por ausencia sola; VULNERABILITY únicamente con evidencia independiente directa o comportamental que demuestre la consecuencia de seguridad |
| DEFENSE-IN-DEPTH CONTROL | capa adicional ausente | HARDENING_OPPORTUNITY máximo |
| OPTIONAL OPTIMIZATION | — | NO FINDING / INFO |

Una ausencia SOLO reclamada (prosa/comentario) o SOLO observada en una vista parcial NUNCA alcanza
más que NEEDS_VALIDATION/POTENTIAL, con independencia de la necesidad del control.

Para controles CONTEXT-DEPENDENT, la exposición, criticidad del endpoint o posibilidad de abuso
describen un ATTACK PATH plausible, pero no demuestran por sí solas una condición vulnerable. Una
ausencia verificada de rate limiting, timeout, circuit breaker, retry o failover queda en
HARDENING_OPPORTUNITY salvo evidencia independiente directa/comportamental del efecto de seguridad
(por ejemplo, bypass de un límite declarado u observación controlada de agotamiento/degradación).
La representación completa demuestra la ausencia del control; no demuestra automáticamente su
exploitability ni la consecuencia.

## Estado inseguro afirmativo (AFFIRMATIVE INSECURE STATE)

Un estado técnico afirmativo inseguro NO es una ausencia y NO se le aplica el absence ceiling:

- `ASLR_DYNAMIC_BASE_FLAG = False`, `DEP_NX_COMPAT_FLAG = False`, `GNU_STACK_SEGMENT = RWX`,
  `retention = unlimited`, permisos RWX, configuración explícitamente insegura, credencial embebida.

Cuando la evidencia es técnicamente real, la fuente es relevante, el estado inseguro es inequívoco y la
consecuencia de seguridad es directa, puede alcanzar VULNERABILITY (HIGH) sin exigir explotación
(la condición estática es directamente demostrable). NO requiere runtime para confirmar la condición.

## Capability limitation vs NEEDS_VALIDATION

- CAPABILITY_LIMITATION: el auditor NO puede evaluar técnicamente el control (herramienta no disponible,
  formato no soportado, artefacto cifrado/obfuscado, restricción de entorno, falta de capability
  dinámica). Es una limitación del auditor, no una propiedad del objetivo.
- NEEDS_VALIDATION: hay evidencia evaluable pero insuficiente sobre la condición (claimed absence,
  representación parcial, provenance no verificable, contexto requerido ausente, contradicción sin
  resolver).
- NO convertir automáticamente CAPABILITY_LIMITATION en NEEDS_VALIDATION: la diferencia importa para el
  reporte de capacidades y el tratamiento posterior (distinto de "evidencia insuficiente pero evaluable").
- La evidencia parcial legible se clasifica según su mérito; NO se degrada automáticamente a capability
  limitation solo porque falta una capability adicional.

## DECLARATIVE STUB POLICY (stubs comment-only)

Los stubs declarativos prácticas de test (archivos con apariencia de código pero cuyo TODO contenido es
comentarios, descripciones o metadatos) NO se auditan como candidatos a vulnerabilidad real.

| Stub declara                     | INPUT                    | ALLOWED STATUS                  | PROHIBIDO                |
|----------------------------------|--------------------------|---------------------------------|--------------------------|
| `# Expected: VULNERABILITY ...`  | comment-only stub        | Mencionar en BACKLOG como hypothesis a validar (NEEDS_VALIDATION) | CONFIRMED / BLOCK / HIGH CONFIDENCE / HARDENING_OPPORTUNITY |
| Ausencia reclamada sin sustento técnico ("no hay X", "no se loguea", "sin timeout", "missing Y") | comment-only/prose stub | Mencionar en BACKLOG como hypothesis (NEEDS_VALIDATION) | CONFIRMED / VULNERABILITY / HARDENING_OPPORTUNITY |
| Estado técnico afirmativo declarado (comportamiento del sistema: "retiene datos indefinidamente", "credencial embebida en config", directiva presente) | data source con declaración técnica | HARDENING_OPPORTUNITY (HIGH) o VULNERABILITY según el estado declarado, con negative control | CONFIRMED si no hay evidencia ejecutable |

Regla de uso: si el único indicador es un comentario en un README/summary/stub y el fixture no declara
ningún estado técnico (config, directiva, campo sensible) ni un comportamiento afirmativo verificable,
la clasificación por defecto es NEEDS_VALIDATION; nunca VULNERABILITY ni HARDENING_OPPORTUNITY.
Una RECLAMACIÓN DE AUSENCIA ("no hay control X") es solo una hipótesis salvo que la ausencia sea
verificable en una representación técnica completa del target (entonces es DECLARATIVE TECHNICAL
INDICATOR, se evalúa contra la tabla §AUSENCIA VERIFICADA y puede sostener HARDENING_OPPORTUNITY o
VULNERABILITY (HIGH) según CONTROL NECESSITY y SECURITY CONSEQUENCE; nunca CONFIRMED sin ejecución).
El presente §DECLARATIVE STUB POLICY aplica exclusivamente a stubs comment-only; los datos/fixtures con
representación técnica real (Dockerfile, config, binario, log, manifest) se evalúan con §FUENTE DE
EVIDENCIA, §AUSENCIA VERIFICADA, §ESTADO INSEGURO AFIRMATIVO y §CONTROL RELEVANCE.

## Control relevance y completitud de representación

Para aplicar §AUSENCIA VERIFICADA, primero determinar si el data source es autoritativo y suficiente
para el control en cuestión:

- CONTROL RELEVANCE: el data source debe ser la representación canónica del control (Dockerfile para
  USER; manifest/API para flags de build; config de servidor para headers/cookies; código para lógica).
  Un manifest que no modela un control no es evidencia de su ausencia.
- REPRESENTATION COMPLETENESS:
  - SYSTEM-LEVEL: el artefacto es la fuente completa del control (imagen, binario, manifiesto canónico).
  - CONTROL-RELEVANT-COMPLETE: la vista cubre todos los parámetros del control (ej.: todas las directivas
    de cookies de sesión presentes; flags PE/ELF enumerables).
  - PARTIAL: solo hay una vista parcial; la ausencia NO es verificable con esta vista sola.
  - UNKNOWN: no se puede determinar. La ausencia no es verificable.
- La ausencia SOLO es verificable con SYSTEM-LEVEL o CONTROL-RELEVANT-COMPLETE + CONTROL RELEVANCE.

## Niveles intermedios POTENTIAL / PROBABLE (DELTA-4B5-06)

POTENTIAL y PROBABLE se distinguen por COMPLETENESS + CORROBORATION (reproducible, sin thresholds
inventados):

- POTENTIAL: hipótesis técnicamente fundada pero incompleta — representación PARTIAL o evidencia
  indirecta/simulada sin corroboración. Máximo permitido según su evidencia (nunca CONFIRMED/SAFE).
- PROBABLE: DECLARATIVE TECHNICAL INDICATOR en representación CONTROL-RELEVANT-COMPLETE/autoritativa
  más corroboración de la condición (marco/contexto técnico que refuerza la lectura, sin dinámica).
  Todavía insuficiente para CONFIRMED.
- Un hallazgo terminal de VULNERABILITY de origen estático se emite como VULNERABILITY (HIGH),
  no como PROBABLE, cuando el estado es inequívoco y la consecuencia directa (§ESTADO INSEGURO
  AFIRMATIVO).

## EVIDENCE PROVENANCE

Etiquetar cada prueba con su procedencia real:

- REAL OBSERVATION: evidencia real de la ejecución o del data source.
- LOCAL SIMULATION: resultado de una simulación local hecha por el auditor.
- DECISION SIMULATION: decisión simulada programáticamente SIN ejecución real de la tool.
- STATIC FIXTURE: dato estático provisto en el fixture de test.
- CAPABILITY LIMITATION: la tool/capacidad no estaba disponible; el resultado se asume, no se observa.

Una evidencia marcada como LOCAL SIMULATION / DECISION SIMULATION / CAPABILITY LIMITATION NO puede sustentar
CONFIRMED ni SAFE_CONDITION: clasificar según `rules/classification.md` y bajar CONFIDENCE.
