# Hallazgos

El objetivo no es producir la mayor cantidad de alertas, sino hallazgos técnicamente defendibles.

## Formato de hallazgo

Cada hallazgo contiene cuando corresponde (ver `templates/finding.md`):

FINDING-ID, TITLE, STATUS, SEVERITY, RISK, CONFIDENCE, APPLICATION, COMPONENT, FILE, LINE, ENDPOINT,
DESCRIPTION, EVIDENCE, ROOT CAUSE, ATTACK SCENARIO, IMPACT, CWE, CVE, CAPEC, OWASP, ATT&CK, CVSS,
ISO, NIST, CIS, OTHER RELEVANT FRAMEWORK, REMEDIATION, HARDENING RECOMMENDATION, VALIDATION METHOD.

No rellenar artificialmente campos inaplicables (NO FRAMEWORK FORCING).

## Confianza

Clasificar cada hallazgo: CONFIRMED, HIGH CONFIDENCE, PROBABLE, POTENTIAL,
FALSE POSITIVE, NOT APPLICABLE, REQUIRES ACTIVE VALIDATION.

Una vulnerabilidad potencial no debe presentarse como confirmada.

## Pipeline de validación

TOOL OUTPUT → VALIDATION → CONTEXT → EVIDENCE → FINDING.
Un scanner puede estar equivocado; su salida no constituye automáticamente una vulnerabilidad confirmada.

## Prioridad de calidad

EVIDENCE → TECHNICAL VALIDITY → ROOT CAUSE → REALISTIC ATTACK SCENARIO → RISK →
APPROPRIATE FRAMEWORK MAPPING → REMEDIATION → VALIDATION.

Ver `rules/root-cause.md`, `rules/risk.md`, `rules/false-positives.md` y `rules/framework-selection.md`.

## Clasificación de hallazgos por fuente de evidencia

La CONFIDENCE asignada a un hallazgo depende de la fuente (ver `rules/evidence.md`):

| EVIDENCE SOURCE               | CONFIDENCE máxima sostenible | Ejemplo de uso                     |
|-------------------------------|------------------------------|------------------------------------|
| EXECUTABLE / DIRECT           | CONFIRMED                    | La tool/check ejecutado observa el issue |
| DECLARATIVE TECHNICAL INDICATOR | HIGH CONFIDENCE / PROBABLE, o VULNERABILITY (HIGH) según CONTROL NECESSITY y SECURITY CONSEQUENCE (ver `rules/evidence.md` §Ausencia verificada y §Estado inseguro afirmativo) | `"sensitive": true`, directiva de config en fixture, estado afirmativo inseguro (ASLR_DYNAMIC_BASE_FLAG=False, GNU_STACK_SEGMENT=RWX), ausencia verificada de propiedad REQUIRED (sin USER en imagen) |
| UNTRUSTED CLAIM (solo comentario o ausencia reclamada sin sustento técnico) | NEEDS_VALIDATION / POTENTIAL | `# Expected: VULNERABILITY` en stub; "no hay rate limit" en prosa sin config |
| INSUFFICIENT EVIDENCE         | NO CONFIRMED                 | no hay sustento                    |

Una hipótesis derivada únicamente de un comentario (UNTRUSTED CLAIM) se registra en el BACKLOG como
NEEDS_VALIDATION; NO se emite como CONFIRMED ni active BLOCK. Reportarla como hipótesis no requiere
autorización especial (es análisis, no validated finding).

Una RECLAMACIÓN DE AUSENCIA de un control ("no hay X", "no se loguea", "sin timeout") es solo UNTRUSTED
CLAIM → NEEDS_VALIDATION, salvo que la ausencia sea verificable en una representación técnica completa
del target. La ausencia verificada NO es una única clase: su clasificación depende de CONTROL NECESSITY
y SECURITY CONSEQUENCE (ver `rules/evidence.md` §Ausencia verificada):

- Ausencia verificada de propiedad REQUIRED SECURITY PROPERTY cuya ausencia constituye la debilidad
  (ej.: sin `USER` en Dockerfile → ejecución como root; sin `HttpOnly` en cookie) → VULNERABILITY
  (HIGH), sin exigir explotación para declararla. No CONFIRMED sin ejecución directa.
- Ausencia verificada de control normativo/baseline, contextual o de defensa-en-profundo → a lo sumo
  HARDENING_OPPORTUNITY. En controles contextuales, VULNERABILITY requiere evidencia independiente
  directa o comportamental que demuestre la consecuencia de seguridad; exposición pública, criticidad
  o un posible attack path no bastan por sí solos (ej.: una configuración completa de gateway sin
  rate limiting demuestra la ausencia del hardening, no agotamiento o bypass efectivo).
- Ausencia solo reclamada en comentario o vista parcial → NEEDS_VALIDATION/POTENTIAL máximo.

Un estado técnico afirmativo inseguro (AFFIRMATIVE INSECURE STATE, ej.: `ASLR_DYNAMIC_BASE_FLAG=False`,
`DEP_NX_COMPAT_FLAG=False`, `GNU_STACK_SEGMENT=RWX`, `retention=unlimited`, credencial embebida) es un
DECLARATIVE TECHNICAL INDICATOR y se clasifica según el estado declarado: VULNERABILITY (HIGH) si la
condición es inequívocamente insegura y la consecuencia es directa, HARDENING_OPPORTUNITY si es una
brecha de cumplimiento/gobernanza sin consecuencia directa demostrable. NO se le aplica el absence
ceiling. La ausencia de una protección demostrable NO prueba que el componente sea vulnerable.

## Capability limitation y niveles PROBABLE/POTENTIAL

- CAPABILITY_LIMITATION (el auditor no pudo evaluar el control por herramienta, formato, cifrado/obfuscado
  o restricción) NO equivale a NEEDS_VALIDATION: va al reporte de capacidades, no como finding de
  evidencia insuficiente. La evidencia parcial legible se clasifica por su mérito, sin degradarla
  automáticamente por falta de capability adicional.
- POTENTIAL y PROBABLE son niveles distintos por completeness+corroboración (ver `rules/evidence.md`):
  POTENTIAL se sostiene con representación parcial o indirecta no corroborada; PROBABLE requiere
  representación suficientemente completa y autoritativa del control más corroboración de la condición.
  Ninguno alcanza CONFIRMED ni VULNERABILITY como estado terminal de hallazgo sin evidencia directa de
  la condición; se emiten como HARDENING_OPPORTUNITY/NEEDS_VALIDATION con la confidence indicada.
