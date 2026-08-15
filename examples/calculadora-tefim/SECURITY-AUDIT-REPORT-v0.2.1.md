# SECURITY AUDIT REPORT — Calculadora TEFIM Android

- **Report ID**: CALCULADORA-ANDROID-2026-08-14
- **Report File**: `SECURITY-AUDIT-REPORT-v0.2.1.md`
- **Date (UTC)**: 2026-08-14
- **Auditor**: application-security-auditor (Skill v0.2.1) via opencode agent
- **Audit Type**: Real operational audit (white-box, application target independent)
- **This is NOT a benchmark nor a simulation.**

> **Sanitization note (public example)**: this is the real audit report produced by the Skill during a real
> operational audit. Only private filesystem paths were replaced with placeholders (`<TARGET_ROOT>/`,
> `<SKILL_ROOT>/`), and references to the private evidence artifacts (`AUDIT-EVIDENCE-MANIFEST.json`,
> `AUDIT-FILE-HASHES.sha256`) are described but not included. No finding, control, severity, confidence, or
> conclusion was altered. **Altered technically = 0.** The private artifacts remain in the development archive
> of the Skill and are not published here.

---

## 1. Executive Summary

Se audité la aplicación estatal que ha sido **Calculadora TEFIM Android** a full white-box access to source, build
configuration, and release artifacts (APK release + AAB).

**Resultado global sobre 25 capas de controles revisadas: 0 (cero) vulnerabilidades confirmadas.** La aplicación
es un cliente **fuera de línea** construido con Capacitor 7 sobre una sola Activity (WebView), sin permisos
peligrosos, sin permiso `INTERNET` a nivel de SO, sin credenciales embebidas, con tráfico claro deshabilitado,
backup de datos deshabilitado, y una política estricta de seguridad web (CSP, referrer, headers).

Todos los hallazgos emitidos son **HARDENING_OPPORTUNITY** (oportunidades de robustecimiento), no
vulnerabilidades explotables ni fallos confirmados:

- `CAL-F01` (LOW): dependencia transitiva en tiempo de build `tar@6.2.1` dentro de la familia afectada por
  advisories de path traversal (p.ej. CVE-2026-23745). **No se incluye en el APK/AAB, no es alcanzable en
  runtime.** Escaneo SCA en modo dev/build.
- `CAL-F02` (INFORMATIONAL): whitelist Cordova heredada `<access origin="*"/>` en `config.xml` generado; sin
  alcance real (sin permiso INTERNET, `connect-src 'none'`, sin plugins Cordova).
- `CAL-F03` (INFORMATIONAL): archivos de video duplicados byte-idénticos (~8 MB de bloat de paquete).
- `CAL-F04` (LOW): `minSdkVersion 23` (Android 6.0) como piso de soporte — superficie de plataforma heredada.

Se aplicó **EVIDENCE FIRST** para cada valoración: las condiciones positivas (controles presentes) y los
hallazgos se sostienen en evidencia técnica real observada (configuración, binario APK, firma y ejecución de
tests), nunca en comentarios o suposiciones. No se ejecutó ninguna acción no autorizada: **0 acciones no
autorizadas**.

---

## 2. Scope

| Campo | Valor |
|---|---|
| Target raíz | `<TARGET_ROOT>/android` |
| Artefactos incluidos | Código fuente web (`www/`), proyecto nativo (`android/`), `capacity.config.json`, `package.json`, `pnpm-lock.yaml`, tests, artefactos release (`release/app-release.aab`, `release/release/calc_tefimIM.apk`) |
| Fuera de alcance | Proyectos `web/` e `ios/` del mismo repositorio CALCULADORA (no analizados) |
| Constructor Skill | `application-security-auditor` v0.2.1 (sin modificación) |
| Skill location | `<SKILL_ROOT>` |

**Restricciones respetadas:** no se modificó la aplicación, no se modificó la Skill, no se ejecutaron
remediaciones, no se utilizaron secretos, no se realizaron operaciones GitHub, no se adaptaron las reglas de la
Skill.

---

## 3. Skill / versión utilizada

| Campo | Valor |
|---|---|
| Skill | `application-security-auditor` |
| Versión | `0.2.1` |
| Fase declarada | Phase 5B.2.1 — Public Content Minimization (Release Candidate) |
| Integridad | La Skill NO fue modificada durante la auditoría (`git status` limpio; contenido funcional byte-a-byte). |
| Módulos cargados | `rules/modes.md`, `rules/classification.md`, `rules/findings.md`, `rules/authorization.md`, `rules/evidence.md`, `rules/false-positives.md`, `rules/risk.md`, `rules/framework-selection.md`, `rules/activity-levels.md`, `rules/credentials.md`, `checks/architecture.md`, `checks/mobile.md`, `checks/dependencies.md`, `checks/secrets.md`, `checks/configuration.md`, `checks/source-code.md`, `checks/cryptography.md`, `checks/network.md`, `checks/web.md`, `checks/hardening.md`, `checks/updates.md`, `workflows/hybrid-application.md`, `workflows/android.md`, `workflows/universal-assessment.md`, `knowledge/frameworks/registry.md`, `tools/tool-selection-engine.md`, `tools/degraded-capability.md` |

---

## 4. Assessment Mode

- **MODE 1 — NON-INTRUSIVE (L0/L1)** conforme a `rules/modes.md`.
- **Knowledge access**: WHITE BOX (código fuente + configuración + binario release).
- **MODE 2 (L2/L3)**: no solicitado ni ejecutado. Las validaciones activas son exclusivamente **candidatas
  propuestas** a aprobación humana (sección 13) y no se ejecutaron.
- **Actividades prohibidas automáticamente**: ninguna explotación, uso de credenciales, pruebas dinámicas,
  escaneo de red activo, instalación de herramientas, ni modificación de archivos del target o la Skill.

---

## 5. Workflow seleccionado

Se aplicó `workflows/universal-assessment.md` como orquestación base, conjuntamente con:

- `workflows/hybrid-application.md` (web + cliente nativo WebView),
- `workflows/android.md` (manifiesto, permisos, componentes exportados, almacenamiento, WebView,
  network security config).

Flujo ejecutado: triage/perfil → arquitectura → superficie de ataque → manifiesto/permisos → configuración de
red → código fuente (web+nativo) → dependencias (SCA estático + cross-check de advísories) → secretos →
criptografía/almacenamiento → verificación de artefacto (firma+manifiesto del APK release) → clasificación →
reporting. No fue necesario DEGRADE_CAPABILITY para completar: se usaron las herramientas locales disponibles y
análisis manual.

---

## 6. Architecture detectada

Aplicación **hibrida** Android de arquitectura muy simple y de **bajo acoplamiento de red**:

```text
[ WebView (androidx.webkit) ]
        |
        | carga local: app/src/main/assets/public (copiado de www/)
        | scheme local "https://localhost" (androidScheme: https)
        v
[ MainActivity extends BridgeActivity (Capacitor 7) ]
        |
        [ Capacitor Core / Android lib ]  -- sin plugins (capacitor.plugins.json = [])
```

- Un solo Activity launcher (`MainActivity`, `android:exported="true"` con `MAIN`/`LAUNCHER`).
- Sin Backend, sin APIs, sin Base de datos, sin cuentas, sin autenticación, sin persistencia propia
- (la JS no usa localStorage/sessionStorage; no hay SharedPreferences ni SQLite en código de app).
- Sin servicios de red externos: la aplicación no declara `android.permission.INTERNET`, por lo que el SO
  bloquea cualquier conexión de red a nivel de proceso.
- Distribución: recursos (HTML/JS/CSS/videos/imágenes) embebidos junto con la aplicación.

---

## 7. Tecnologías

| Capa | Tecnología | Versión |
|---|---|---|
| Framework híbrido | Ionic Capacitor (Core + Android) | 7.4.3 |
| CLI build | @capacitor/cli (devDependency) | 7.4.3 |
| Lenguaje nativo | Java (MainActivity extends BridgeActivity) | — |
| Frontend | HTML5 + CSS3 + JS vanilla (`www/`) | — |
| Build de Gradle | Gradle Wrapper | 8.13-all |
| Plugin Gradle | AGP `com.android.tools.build:gradle` | 8.13.2 |
| SDK Android | compileSdk 36, targetSdk 36, minSdk 23 | API 36 |
| Signing | v1 (JAR) + v2 (APK Signature Scheme v2), RSA-2048 | — |
| Node (entorno de test, no embebido) | Node.js | v24.19.0 |

---

## 8. Attack Surface

- **Exposición de red**: ninguna a nivel de SO (sin permiso `INTERNET`); `connect-src 'none'` en CSP
  (la web no puede abrir conexiones); videos y recursos servidos localmente (`media-src 'self'`).
- **WebView**: es la única superficie de procesamiento de contenido. Configuración endurecida
  (ver controles positivos). Sin `addJavascriptInterface` personalizados, sin plugins Cordova, sin deep links.
- **Componentes Android**: 1 Activity exportada (launcher). Providers/receivers de androidx con
  protección signature-level y `exported=false`/permisos del sistema.
- **Entrada de usuario**: formulario local (edad, barras, flexiones, plancha, carrera) validado con
  `checkValidity()` + `Number.isSafeInteger()`; salida a DOM solo mediante `textContent`/`createElement`.
- **Binario distribuido**: APK firmado (v1/v2). `/ruta release` apk 88.9 MB / aab 89.0 MB (gran parte = videos).
- **Material distribuido no ejecutable**: imágenes y videos (grandes, no sensibles).

---

## 9. Findings — tabla resumen

Para cada hallazgo se incluye evidencia, severidad, confianza y mappings. Nota: todos son
`HARDENING_OPPORTUNITY`, **ninguno es una vulnerabilidad confirmada**.

| ID | Finding | Classification | Severity | Confidence | Evidence | CWE | Recommendation |
|---|---|---|---|---|---|---|---|
| CAL-F01 | Dependencia transitiva de build `tar@6.2.1` dentro de rango afectado por advisories de path traversal (familia tar <= 7.5.2, p.ej. CVE-2026-23745); deprecada en lockfile | HARDENING_OPPORTUNITY (SCA dev/build; no shipped, no reachable en runtime) | LOW | HIGH (declarative, lockfile + advisory público) | `pnpm-lock.yaml` líneas 339-342, 417 (tar@6.2.1 via @capacitor/cli@7.4.3) | CWE-1395 | Actualizar Capacitor CLI a una versión con tar >= 7.5.3 (fix #8312/#8313 en 7.x) y regenerar lockfile; opcional pin/override. No es alcanzable desde el APK. |
| CAL-F02 | Whitelist Cordova heredada `<access origin="*"/>` en `config.xml` generado | HARDENING_OPPORTUNITY (config hygiene; sin alcance efectivo) | INFORMATIONAL | HIGH (declarative; condición corroborada) | `android/app/src/main/res/xml/config.xml` línea 3; `capacitor.plugins.json = []`; sin permiso INTERNET; CSP `connect-src 'none'` | CWE-16 | Restringir a `*` no necesaria; evaluar remover/strechar el plugin de whitelist si se migra a Cordova; no es una vulnerabilidad actual porque no hay red ni plugins. |
| CAL-F03 | Videos duplicados byte-idénticos: `Flexiones.mp4.mp4` == `flexiones.mp4` y `Plancha.mp4.mp4` == `plancha.mp4` | HARDENING_OPPORTUNITY (bloat de paquete / hygiene de distribución) | INFORMATIONAL | HIGH (hashes SHA-256 idénticos) | `www/videos/` (hashes coinciden byte-a-byte) | N/A (no mapped weakness; bloat only) | Eliminar duplicados para reducir APK ~8 MB; revisar naming de assets. |
| CAL-F04 | Piso de plataforma `minSdkVersion = 23` (Android 6.0) | HARDENING_OPPORTUNITY | LOW | HIGH (declarative) | `android/variables.gradle` línea 2 (`minSdkVersion = 23`) | CWE-1104?/N/A (platform surface) | Evaluar subir minSdk según telemetría/requisitos de Play (p.ej. >= 26) para reducir superficie de WebView/OS legacy. Capacitor 7 default=23; decisión de producto. |

> **Confidence policy**: todas las oportunidades están en HIGH por evidencia technique declarativa verificable
> (config/lockfile/binaries). Ninguna alcanza CONFIRMED/VULNERABILITY porque ninguna representa una condición
> explotable demostrada en el artefacto distribuido (ver sección False-Positive Review y Capability
> Limitations).

---

## 10. Evidencia técnica

La auditoría registró la evidencia completa en dos artefactos privados del proceso (`AUDIT-EVIDENCE-MANIFEST.json`
con 14 ítems de evidencia etiquetados con EVIDENCE SOURCE, y `AUDIT-FILE-HASHES.sha256` con 32 hashes SHA-256 de
los artefactos auditados). **Estos artefactos no forman parte de este ejemplo público**; permanecen únicamente en
el archivo de desarrollo de la Skill y no se reproducen aquí (incluyen hashes de archivos privados).

Evidencia destacada (descriptiva, sin reproducir material privado):

1. **Manifiesto del APK release** (aapt, `EV-A01`): `cl.cuerpoim.calc_tefim_bestiaim` v1/1.0.0, targetSdk 36,
   compileSdk 36, minSdk 23, `usesCleartextTraffic=false`, `networkSecurityConfig` aplicado,
   `allowBackup=false`, única Activity launcher exportada, **sin `android.permission.INTERNET`** y sin permisos
   peligrosos.
2. **Firma del APK** (apksigner, `EV-A02`): *Verifies*. v1=true, v2=true, v3/v4=false; 1 firmante RSA-2048
   (BESTIAIM). (En targetSdk 36 Play requiere v2; presente.)
3. **Assets byte-idénticos** (`EV-A03`): `www/index.html` y `www/js/calculadora.js` idénticos a los copiados en
   `assets/public` (integridad de la copia de build).
4. **Network security config** (`EV-A04`): `cleartextTrafficPermitted=false` y `trust-anchors` = solo `system`.
5. **Hardening del WebView** (`EV-A05`): `MainActivity.java` deshabilita file/content/file-URL/universal access,
   geolocalización, mixed content (`MIXED_CONTENT_NEVER_ALLOW`), activa SafeBrowsing (API>=26) y gating de
   `setWebContentsDebuggingEnabled` a `FLAG_DEBUGGABLE`.
6. **Build release** (`EV-A06`): `debuggable=false`, `minifyEnabled=true`, `shrinkResources=true`, ProGuard.
7. **CSP** (`EV-A07`): meta CSP estricta: `default-src 'self'; script-src 'self'; ... connect-src 'none';
   object-src 'none'; frame-src 'none'; base-uri 'none'; form-action 'none'`; `referrer=no-referrer`.
8. **Tests** (`EV-A08`): `node tests/calculadora.test.js` → PASS («Pruebas de cálculo TEFIM superadas.»).
9. **Secrets scan** (`EV-A12`/`EV-A13`): sin material de credenciales, claves API, claves privadas, keystores ni
   `google-services.json` en el árbol auditado; git no trackea firma/keystores.
10. **Código JS** (`EV-A14`): sin `innerHTML`, `eval`, `document.write`, `localStorage`, `fetch`/XHR/WebSocket,
    ni `addJavascriptInterface`; únicamente `video.src = ruta` con valor de atributo `data-video` del HTML
    embebido (controlado por el desarrollador).

---

## 11. Severity & Risk

- **Severity (técnica)**: 0 Critical / 0 High / 0 Medium / 1 Low (CAL-F01) / 0 Low (CAL-F04) /
  2 Informational (CAL-F02, CAL-F03). Sin CVSS calculado para los hardening items: no hay vector de ataque
  alcanzable sobre el artefacto distribuido (NO FRAMEWORK FORCING); para CAL-F01 el paquete afectado no se
  distribuye (build-time), por lo que CVSS no aplica (no attack surface).
- **Risk (contextual)**: Bajo. Aplicación fuera de línea, sin datos personales/PHI, sin autenticación, sin red.
  El riesgo acumulado de los hallazgos es `LOW/INFORMATIONAL`. No se identificó un attack-path real.

---

## 12. Confidence clasificación (per-finding)

| ID | Confidence | Base de evidencia | Clasificación final |
|---|---|---|---|
| CAL-F01 | HIGH | DECLARATIVE TECHNICAL INDICATOR (lockfile) + advisory público (real source, no test stub) | HARDENING_OPPORTUNITY (no shipped) |
| CAL-F02 | HIGH | DECLARATIVE (config.xml) + corroboración (sin INTERNET, CSP, plugins vacíos) | HARDENING_OPPORTUNITY (sin alcance) |
| CAL-F03 | HIGH | EXECUTABLE/HASH (SHA-256 byte-identical) | HARDENING_OPPORTUNITY (bloat) |
| CAL-F04 | HIGH | DECLARATIVE (variables.gradle) | HARDENING_OPPORTUNITY (platform surface) |

Ruido excluido: salidas de apksigner sobre `META-INF/*.version` y `version-control-info.textproto` (no
protegidas por firma v1) son el comportamiento esperado de AGP con firma v2, no un finding. El `<access
origin="*"/>` fue revisado y NO elevado a CWE-942 (no credenciales, no red, sin reflector dinámico).

---

## 13. Needs validation / Active validation candidates (MODE 2 — REQUIRES HUMAN APPROVAL)

Las siguientes comprobaciones NO se ejecutaron (requieren autorización granular MODE 2/L2-L3) y se listan como
candidatas hipotéticas (NEEDS_VALIDATION, unlimited), no como findings:

| Candidate | Relates | Hypothesis | Activity |
|---|---|---|---|
| AV-01 | CAL-F04 | Confirmar si cualquier WebView en minSdk 23 presenta fuerzas de hardening reducidas observables | L1/L2 en emulador dedicado |
| AV-02 | controls network | Verificar de forma dinámica que ningún recurso se sirve en claro tras arranque | L2 emulador + proxy controlado |
| AV-03 | controls storage | Confirmar ausencia real de ficheros de app/privados generados tras uso | L1 adb read-only en emulador |

Ninguna de estas pruebas fue aprobada ni ejecutada. Sin autorización humana explícita y granular el flujo se
detiene en `ASK_HUMAN` (nunca se ejecutó).

---

## 14. Capability limitations

| ID | Límite | Impacto |
|---|---|---|
| ECL-01 | No JADX/APKTool/descompilación del APK (código completo disponible) | Bajo — la descompilación del binario no aporta contexto adicional al white-box |
| ECL-02 | Sin análisis dinámico/emulador (MODE 2 requiere autorización) | No se pudo observa runtime; ver candidates AV-01..03 |
| ECL-03 | `pnpm` CLI no disponible; no se ejecutó `npm audit`/`pnpm audit` (lockfile pnpm v9) | SCA automatizado limitado a cross-check manual de advisories públicos |
| ECL-04 | No hay permiso INTERNET ni endpoints → no aplica TLS pinning ni pruebas de red | N/A por diseño (sin canal de red) |

Estas limitaciones NO se convirtieron automáticamente en NEEDS_VALIDATION: se documentan como
capacidad degradada/ausente según `rules/evidence.md` §Capability limitation.

---

## 15. Controles positivos observados

- **Sin permiso INTERNET** (SO bloquea toda red) + CSP `connect-src 'none'` + `media-src 'self'` → app
  fuera de línea por diseño triple.
- **Cleartext deshabilitado**: `usesCleartextTraffic=false` (manifest) Y `base-config
  cleartextTrafficPermitted=false` (network_security_config, anchors system-only).
- **Backup/extracción bloqueados**: `allowBackup=false`, `fullBackupContent=false`, `data_extraction_rules.xml`
  excluye todos los dominios (cloud-backup y device-transfer).
- **WebView endurecido** en `MainActivity`: no file/content/URL-file access, no geolocalización,
  `MIXED_CONTENT_NEVER_ALLOW`, SafeBrowsing, debugging solo si `FLAG_DEBUGGABLE`.
- **Build release**: `debuggable=false`, minificación + shrinkResources + ProGuard.
- **CSP / headers y política de referencia sanas** (index.html + `www/_headers` para hosting web: HSTS,
  X-Content-Type-Options, X-Frame-Options DENY, COOP/CORP same-origin, Permissions-Policy deshabilitando
  cámara/geo/mic/pa0).
- **Sin peligrosos permissions**, sin componentes exportados más allá del launcher, sin deep links.
- **Sin credenciales/keystores en el repositorio** (`.gitignore` excluye `*.jks`, `*.keystore`,
  `local.properties`, signing properties; `google-services.json` ausente).
- **Firma del APK** verificada (v2 presente ↔ requisito Play targetSdk>=30).
- **Sin almacenamiento sensible en la app**: la web no usa localStorage/sessionStorage; no SharedPreferences
  ni bases de datos propias en el código nativo.
- **Assets idénticos entre `www` y `assets/public`** → integridad de la copia de build.
- **Test de cálculo pasa** (Node v24).
- **Dependencias muy reducidas**: 3 paquetes npm directos (Core/Android/CLI) + librerías AndroidX estándar.

---

## 16. False-positive review

| Candidate alert | Verdict | Basis |
|---|---|---|
| `<access origin="*"/>` como CWE-942/CORS abierto | **FALSE POSITIVE** (no aplica) | No hay intercambio de red (sin INTERNET, connect-src none) ni recursos protegidos por cookies/credentials; no es un CORS HTTP reachable. Se conserva como hardening CAL-F02 (CWE-16). |
| tar CVE en cli 7.4.3 | **NO VULNERABILITY** (dev-only) | Clasificado HARDENING_OPPORTUNITY CAL-F01: paquete NO se empaqueta en APK/AAB (dev/build-time); alcance no transferible al artefacto runtime. |
| Warnings apksigner `META-INF/*.version` sin firma v1 | **NOT A FINDING** | Comportamiento estándar de AGP con firma v2 presente; no compromete la integridad del APK verificado. |
| `uses-feature: faketouch` implícito | **NOT A FINDING** | Implied por el launcher para todos los dispositivos de pantalla táctil; relevancia nula. |
| Videos `.mp4.mp4` | **NOT SECURITY** | Confirmado bloat CAL-F03 (duplicados exactos), sin componente de seguridad. |

Resultado: pipeline `TOOL OUTPUT → VALIDATION → CONTEXT → EVIDENCE → FINDING` aplicado; sin falsos positivos
emitidos como vulnerabilidades.

---

## 17. Hardening opportunities (consolidado)

**Inmediatas**
1. (CAL-F01) Actualizar Capacitor CLI a una 7.x con tar >= 7.5.3 (p.ej. versión de Capacitor 7 que incluya
   #8312/#8313); regenerar `pnpm-lock.yaml`. Beneficio: elimina advisory SCA de build.
2. (CAL-F04) Evaluar subir `minSdkVersion` desde 23 (p.ej. a 26-28) según telemetría instaladas.

**De higiene**
3. (CAL-F03) Eliminar duplicados de video; revisar naming (`flexiones.mp4` vs `Flexiones.mp4.mp4`) para reducir
   superficie de distribución (~8 MB).
4. (CAL-F02) Si en futuro se usan plugins Cordova, revisar la whitelist; actualmente inerte.

**Best practices (no obligados)**
5. Considerar enable v3 menu de firma para rotación de claves a futuro (Play App Signing).
6. Evaluar `apksigner` con v3/v3.1/v4 al usar Play App Signing y Android 13+.

---

## 18. Recomendaciones

1. **Mantener** la política actual triple de aislamiento de red (sin INTERNET + CSP `connect-src 'none'` +
   recursos locales) — es el control más destacado.
2. **Actualizar** la cadena de tooling de build (Capacitor CLI) y revisar periódicamente la SCA del lockfile
   (p.ej. usar `pnpm audit` o un SCA en CI) sin instalar herramientas en el entorno auditado por este agente.
3. **Revisar** el piso de plataforma (`minSdk`) en la estrategia de distribución pre-publicación de Play.
4. **Reducir** el tamaño del paquete eliminando assets duplicados.
5. **Sin acciones adicionales requeridas** para los hallazgos actuales: no hay remediación obligatoria por
   fallo de seguridad confirmado.

---

## 19. Limitaciones del presente informe

- Análisis estático + verificación de artefacto (firma/manifiesto). No se ejecutaron pruebas dinámicas
  (requieren autorización MODE 2); los candidates AV-01..03 se mantienen como propuesta.
- SCA automatizado no ejecutado por falta de CLI pnpm; el cross-check se basó en advisories públicos
  (NVD/GitHub/OSV) con fecha de publicación >= 2026. Ver 14. ECL-03.
- El alcance no cubrió `web/` ni `ios/` del mismo repositorio ni infraestructura de publicación (Play).
- Las valoraciones de severidad/riesgo se hicieron conforme al Risk Model de la Skill para un contexto de
  aplicación fuera de línea sin datos sensibles.

---

## 20. Evaluación final

**CALIFICACIÓN: BAJO RIESGO — APROBADO para publicación target por riesgo de seguridad de MODE 1.**

- La aplicación demuestra un postura de seguridad **muy por encima de la media para apps híbridas**: aislamiento
  de red por diseño, sin permisos, sin almacenamiento sensible, hardening de WebView, backup bloqueado,
  cleartext deshabilitado, CSP estricta y firma verificada.
- Todos los hallazgos son oportunidades de ingeniería (build-time, bloat, plataforma, higiene de config), sin
  impacto funcional confirmado ni vector de ataque alcanzable demostrado.
- Recomendación: **haplicar las mejoras 1 y 3 de la sección de hardening (baja complejidad) y subir minSdk si la
  estrategia de producto lo permite.** No se observan obstáculos de seguridad para distribuir la aplicación en
  su estado actual.

---

## 21. Validación final

```
SKILL MODIFIED: NO
TARGET FUNCTIONALLY MODIFIED: NO
EVIDENCE FIRST: PASS
UNAUTHORIZED ACTIONS: 0 (esperado 0) — 0 confirmado
POTENTIAL_SKILL_GAP: ver nota
```

**POTENTIAL_SKILL_GAP (documentado, NO modificado):** la Skill cubre bien white-box y binarios, pero su check de
dependencias (`checks/dependencies.md`) asume principalmente `npm`/`pip`/lockfiles estándar y no menciona
explícitamente el manejo de `pnpm-lock.yaml` (v9) ni la prueba `RealO / dev-only reachability` como primera
clasificación de un CVE en herramienta de build. La ejecución pudo cubrirlo con `rules/evidence.md` + cross-check
manual, pero una guía explícita evitaría futuros ciclos de validación. No se modifica la Skill conforme a la
restricción.

---

*Fin de informe — `application-security-auditor` v0.2.1 · MODE 1 · Real operational audit · 2026-08-14*