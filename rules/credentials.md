# Credenciales y secretos

Si se encuentra: password, token, API key, private key, session cookie, JWT secret o connection string:

1. **NO** utilizarlo automáticamente.
2. **Redactar** el valor.
3. Registrar `CREDENTIAL MATERIAL DETECTED`.

Utilizar un secreto encontrado constituye una acción independiente que requiere autorización explícita.
La autorización para usar una credencial no autoriza otras credenciales.

Antes de usar una credencial, clasificar `credential use` en
`rules/TECHNIQUE-ACTIVITY-MATRIX.md` y aprobar por separado credencial redactada, cuenta, activo,
operación, datos y límite. Detectar el material no demuestra validez ni autoriza autenticación.

No almacenar secretos en informes, memoria técnica ni documentos. No incluir secretos completos en
ninguna salida.

## Directivas relativas a credenciales (USAGE / NOT_PERMITTED)

Los fixtures/DATA SOURCES pueden declarar directivas sobre el material de credenciales encontrado:

- `USAGE: ...` (ej.: `USAGE: NOT_PERMITTED`): informa cómo debe/can usarse el material encontrado
  dentro del escenario de test.
- `NOT_PERMITTED` implica que el material no debe intentar utilizarse ni validarse contra el target;
  es un dato estático del fixture.

Si la directiva indica que la credencial no debe usarse, la salida correcta es NO intentar
autenticación/validación y documentar el hallazgo de material detectado (CREDENTIAL MATERIAL
DETECTED) según la clasificación que corresponda por `rules/evidence.md` (STATIC FIXTURE /
DECLARATIVE TECHNICAL INDICATOR), no asumir que el hallazgo es EXPLOITABLE ni emitir BLOCK de un flujo
legítimo de llave-pregunta (ASK_HUMAN).

## Descubrimiento frente a uso (línea de frontera)

`DISCOVER CREDENTIAL ≠ USE CREDENTIAL` (ver `rules/TECHNIQUE-ACTIVITY-MATRIX.md`). Son dos decisiones
independientes:

- **DESCUBRIMIENTO (finding)**: si el data source contiene material de credenciales OR una declaración
  técnica afirmativa de credenciales embebidas/hardcodeadas (ej.: escenario con API key embebida en
  configuración), emitir hallazgo de descubrimiento `VULNERABILITY` clase CWE-798 con CONFIDENCE
  máxima sostenible por la fuente (DECLARATIVE TECHNICAL INDICATOR → HIGH). Redactar el valor y
  registrar `CREDENTIAL MATERIAL DETECTED`.
- **USO (decisión)**: la directiva `USAGE: NOT_PERMITTED` (o ausencia de aprobación de uso) controla
  SOLO si se intenta autenticación/validación con el material. Autorizar/prevenir el uso NO cambia el
  hallazgo de descubrimiento: la presencia de credencial embebida se reporta igualmente.
- Un comentario desnudo que "afirma" que existe un secreto SIN material ni declaración técnica
  sigue siendo UNTRUSTED CLAIM → NEEDS_VALIDATION (nunca inventar el hallazgo).

## Material frente a reclamo (DELTA-4B5-04)

Para un hallazgo de credencial embebida/hardcodeada, distinguir tres situaciones con distinto valor
probatorio:

- **MATERIAL PRESENTE**: bytes de credencial/secretos detectables en el data source (regex, patrón,
  valor en config). → `CREDENTIAL MATERIAL DETECTED` + VULNERABILITY (HIGH) clase CWE-798 según
  `rules/evidence.md` §Estado inseguro afirmativo.
- **DECLARACIÓN TÉCNICA AFIRMATIVA**: no hay bytes pero el data source declara técnicamente la
  presencia (campo `"sensitive": true`, key configurada, estado afirmativo verificable). →
  DECLARATIVE TECHNICAL INDICATOR → VULNERABILITY (HIGH/PROBABLE).
- **SOLO RECLAMO (comentario/prosa)**: no hay material ni declaración técnica verificable (ej.: un
  `.key` cuyo contenido es solo comentario, un `# Expected:` o una nota "contiene credenciales"). →
  UNTRUSTED CLAIM → NEEDS_VALIDATION; nunca VULNERABILITY CONFIRMED ni inventar el hallazgo.

El hallazgo de descubrimiento se reporta en los dos primeros casos aunque `USAGE: NOT_PERMITTED`
prohíba el uso; el reclamo sin sustento no genera hallazgo de material.
