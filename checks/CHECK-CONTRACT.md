# CHECK OPERATIONAL CONTRACT

> AUDIT OUTPUT — NOT IMPLEMENTATION.
> Este documento define el contrato mínimo que **todos los checks** de la skill
> deben cumplir. Cada check referencia este contrato y completa sus secciones
> con contenido específico de su dominio.
> 
> Estado: P0.2 — Phase 3A. No inflar profundidad P1/P2.

---

## 1. ESTRUCTURA OBLIGATORIA POR CHECK

Cada archivo en `checks/*.md` debe contener **exactamente** estas secciones
(en este orden, con estos encabezados):

```
## PURPOSE
## APPLICABILITY
## PREREQUISITES
## DEFAULT MODE
## WHAT TO INSPECT
## HOW TO INSPECT
## SECURITY CONDITIONS
## WEAKNESS INDICATORS
## FALSE POSITIVE CONSIDERATIONS
## EVIDENCE TO COLLECT
## RISK CONSIDERATIONS
## FRAMEWORK MAPPING GUIDANCE
## TOOL OPTIONS
## STOP CONDITIONS
## OUTPUT
## OPERATIONAL STATUS
## SPECIALIZED PROCEDURE STATUS
```

---

## 2. DESCRIPCIÓN DE CADA SECCIÓN

### PURPOSE
**Qué evalúa este check.** Una frase concreta del objetivo de seguridad.
Ejemplo: "Evaluar la configuración de autenticación, gestión de sesiones, MFA y almacenamiento de credenciales."

### APPLICABILITY
**Cuándo corresponde utilizarlo.** Tipos de aplicación, tecnologías, condiciones.
Ejemplo: "Aplicable a cualquier aplicación con endpoint de login, API de autenticación o gestión de sesiones. Requiere acceso a código fuente o configuración (WHITE/GRAY BOX). En BLACK BOX: solo observación externa."

### PREREQUISITES
**Qué información/acceso/herramientas necesita antes de empezar.**
- Acceso: código fuente / configuración / binarios / endpoint vivo
- Herramientas: categorías (SAST, secret scanner, etc.) — ver TOOL OPTIONS
- Contexto: Application Profile completado, scope definido

### DEFAULT MODE
**Nivel de actividad por defecto y modo permitido.**
- MODE 1 (L0/L1): SIEMPRE permitido — análisis estático, configuración, dependencias
- MODE 2 (L2/L3): SOLO con autorización humana granular — validación activa
- L4: NUNCA por defecto — requiere aprobación independiente específica
Ejemplo: "DEFAULT MODE: MODE 1 (L0/L1). MODE 2 solo si hay hallazgo que requiera validación activa y autorización."

### WHAT TO INSPECT
**Objetos técnicos concretos que deben revisarse.** Lista explícita.
Ejemplo:
- Políticas de contraseña (longitud, complejidad, historia)
- Algoritmos de hash almacenados (bcrypt, Argon2, PBKDF2, NO SHA-256 directo)
- Configuración de MFA (TOTP, push, SMS, WebAuthn)
- Timeouts de sesión, rotación, revocación
- Endpoints de recuperación de contraseña
- Protección contra enumeración de usuarios
- Almacenamiento de tokens (HttpOnly, Secure, SameSite)
- JWT: algoritmo, expiración, firma, claims

### HOW TO INSPECT
**Procedimiento general seguro (MODE 1).** Pasos de alto nivel, no exhaustivos.
Ejemplo:
1. Identificar endpoints de autenticación (login, register, password reset, MFA enrollment).
2. Revisar código/configuración de almacenamiento de credenciales — buscar hash débil, texto plano.
3. Verificar configuración de sesión: flags de cookie, timeouts, regeneración en login.
4. Analizar flujo MFA: factores soportados, bypass, recovery codes.
5. Revisar protección contra enumeración: mensajes de error genéricos, rate limiting.
6. Verificar JWT/JWS: algoritmo permitido (RS256/ES256), validación de firma, expiración.
7. Documentar hallazgos con evidencia según `rules/evidence.md`.

### SECURITY CONDITIONS
**Qué representa una condición SEGURA (pass) para cada objeto inspeccionado.**
Ejemplo:
- Hash: bcrypt/Argon2/PBKDF2 con cost ≥ 12 / iteraciones ≥ 100k
- MFA: habilitado para cuentas privilegiadas; al menos un factor fuerte
- Sesión: HttpOnly+Secure+SameSite=Lax/Strict; timeout ≤ 30 min inactividad
- JWT: alg RS256/ES256; exp ≤ 1h; firma verificada; sin alg "none"
- Rate limit: ≥ 5 intentos fallidos → bloqueo temporal / captcha

### WEAKNESS INDICATORS
**Señales que justifican investigar un posible hallazgo (no son hallazgos confirmados).**
Ejemplo:
- Hash MD5/SHA1/SHA256 directo detectado en código o BD
- Falta MFA en admin panel
- Cookies de sesión sin HttpOnly/Secure
- JWT con alg "none" o HS256 sin rotación de clave
- Error "usuario no existe" vs "contraseña incorrecta" diferenciados
- Sin rate limiting en /login /password-reset

### FALSE POSITIVE CONSIDERATIONS
**Qué puede producir interpretaciones incorrectas y cómo descartarlas.**
Ejemplo:
- Hash legado en migración: verificar si hay plan de re-hash al login
- MFA opcional por política de negocio: confirmar con owner si es hallazgo
- JWT HS256 en microservicio interno con clave rotada: evaluar riesgo real
- Rate limit en WAF externo no visible en código: verificar infraestructura

### EVIDENCE TO COLLECT
**Evidencia mínima que debe conservarse por hallazgo (ver `rules/evidence.md`).**
- Ubicación: archivo, línea, endpoint, configuración
- Captura: fragmento de código/config (redactado si hay secretos)
- Herramienta/comando usado (si aplica)
- Contexto: versión, framework, entorno

### RISK CONSIDERATIONS
**Factores de riesgo a evaluar (ver `rules/risk.md`).**
- Exploitability: ¿requiere interacción usuario? ¿credenciales válidas?
- Impacto: toma de cuenta, escalada, acceso a datos
- Exposición: internet-facing vs interno
- Controles existentes: WAF, MFA, monitoring
- Attack path: combinación con otros hallazgos (ver `rules/attack-path.md`)

### FRAMEWORK MAPPING GUIDANCE
**Qué familias de frameworks pueden corresponder. NO inventar IDs específicos.**
- Familias CWE de autenticación, sesión, contraseñas y credenciales.
- Familias CAPEC de ataques a autenticación o sesión.
- Categorías OWASP Top 10 y capítulos ASVS/MASVS pertinentes.
- ATT&CK solo cuando el contexto real sea post-explotación.
- CVSS: vector base según contexto y evidencia.
NO forzar mapeo si no aplica (NO FRAMEWORK FORCING).

### TOOL OPTIONS
**Categorías de herramientas que pueden utilizarse (ver `tools/tool-catalog.md`).**
- SAST: Bandit, Semgrep, CodeQL — para patrones de hash débil, JWT inseguro
- Secret scanning: Gitleaks, TruffleHog — credenciales en código
- Config review: manual / linting framework-specific
- Active (MODE 2): Burp/ZAP/Nuclei — solo con autorización para validar brute force, session fixation, etc.

### STOP CONDITIONS
**Cuándo debe detenerse la actividad. Taxonomía común (ver Anexo A).**
Cada check debe listar sus condiciones de parada específicas, por ejemplo:
- EVIDENCE SUFFICIENT: hallazgo confirmado con evidencia mínima → no escalar
- ACCOUNT IMPACT: rate limit activado, cuenta bloqueada → STOP
- CREDENTIAL BOUNDARY: requeriría usar credencial no autorizada → STOP
- TECHNIQUE ESCALATION: pasar de L1 a L2/L3 sin autorización → STOP
- UNEXPECTED STATE CHANGE: la app modifica estado inesperadamente → STOP

### OUTPUT
**Qué debe producir el check.**
- Hallazgos en formato `templates/finding.md`
- Referencias a frameworks según mapeo
- Candidatos de validación activa (si MODE 1 encuentra hallazgo que requiera MODE 2)
- Actualización de `templates/attack-surface.md` y `templates/threat-model.md` si corresponde

### OPERATIONAL STATUS
**Estado operativo del check (valores permitidos):**
- FOUNDATIONAL: estructura contractual completa; procedimiento general seguro; sin profundidad de dominio P1/P2
- PARTIAL: estructura completa; algún procedimiento específico del dominio iniciado
- OPERATIONAL: profundidad de dominio suficiente para ejecución autónoma guiada
- SPECIALIZED: requiere conocimiento experto fuera del alcance base

**En Phase 3A (P0): la mayoría serán FOUNDATIONAL.**

### SPECIALIZED PROCEDURE STATUS
**Estado del procedimiento especializado por dominio.**
Valores:
- `COMPLETE` — procedimiento exhaustivo del dominio implementado
- `PARTIAL — scheduled for Phase 3B+` — iniciado pero requiere expansión P1/P2
- `NOT STARTED` — pendiente de fase posterior

**En Phase 3A: usar `PARTIAL — scheduled for Phase 3B+` o `NOT STARTED` según corresponda. NO declarar `COMPLETE` a menos que el dominio esté realmente completo.**

---

## 3. ANEXO A — TAXONOMÍA DE STOP CONDITIONS (P0.3 / G4-29)

Condiciones de parada estandarizadas. Cada check selecciona las suyas.

| ID | CONDICIÓN | DESCRIPCIÓN | ACCIÓN |
|---|---|---|---|
| SC-01 | EVIDENCE SUFFICIENT | Hipótesis demostrada con evidencia mínima (MINIMUM NECESSARY PROOF) | STOP, report finding, no escalar |
| SC-02 | UNEXPECTED STATE CHANGE | La app modifica estado inesperadamente (escritura, borrado, cambio config) | STOP, preserve evidence, report |
| SC-03 | SERVICE DEGRADATION | Aumento significativo de errores, latencia, pérdida disponibilidad | STOP, report, no reanudar sin auth |
| SC-04 | ACCOUNT IMPACT | Lockout, bloqueo, modificación o comportamiento inesperado de cuentas | STOP, report |
| SC-05 | DATA MODIFICATION | Se modifica información fuera de lo expresamente autorizado | STOP, report |
| SC-06 | DATA EXPOSURE BEYOND NEED | Prueba revela más información que la necesaria para demostrar hallazgo | STOP, redact, report |
| SC-07 | RESOURCE EXHAUSTION | CPU, RAM, storage, conexiones muestran impacto | STOP, report |
| SC-08 | SECURITY CONTROL TRIGGER | WAF, IDS, rate limit, account lockout activado → cambia riesgo | STOP, report |
| SC-09 | SCOPE BOUNDARY | Actividad alcanza activo fuera del scope | STOP, report |
| SC-10 | PRIVILEGE BOUNDARY | Prueba permitiría elevar privilegios más allá de lo autorizado | STOP, request auth |
| SC-11 | CREDENTIAL BOUNDARY | Continuar requeriría usar credenciales no autorizadas | STOP, request auth |
| SC-12 | TECHNIQUE ESCALATION | Continuar requiere pasar a nivel L superior sin autorización | STOP, request auth |
| SC-13 | UNEXPECTED BEHAVIOR | Comportamiento observado no corresponde al esperado y aumenta incertidumbre | STOP, assess, report |

**Regla de decisión (STOP DECISION MODEL):**
```
OBSERVE → STOP CONDITION?
  ├─ NO → continue within authorized scope
  └─ YES → STOP → PRESERVE EVIDENCE → CLASSIFY REASON → REPORT → NEW AUTHORIZATION REQUIRED?
```
Nunca interpretar "la herramienta todavía está ejecutándose" como razón para ignorar una STOP CONDITION.

---

## 4. USO

1. Cada `checks/*.md` incluye al inicio: `> Ref: checks/CHECK-CONTRACT.md`
2. Completa todas las secciones con contenido específico del dominio.
3. Marca `OPERATIONAL STATUS` y `SPECIALIZED PROCEDURE STATUS` honestamente.
4. En revisiones futuras (Phase 3B+), eleva el status conforme se complete profundidad.
