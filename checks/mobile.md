# Check — Mobile Security (Android & iOS)

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar exhaustivamente la seguridad de aplicaciones móviles (Android e iOS) analizando el manifiesto de la aplicación, permisos solicitados, componentes expuestos, almacenamiento local, WebViews, Deep Links y mecanismos de red.

## APPLICABILITY
Paquetes de aplicación móvil Android (APK, AAB) e iOS (IPA) y su código fuente respectivo.

## PREREQUISITES
1. Archivo APK/IPA o código fuente de la aplicación móvil.
2. Herramientas de ingeniería inversa (p.ej. JADX, MobSF, APKTool, class-dump).
3. Entorno de ejecución móvil emulado/físico si se realiza análisis dinámico (bajo autorización).

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático del paquete compilado, descompilación de código fuente y revisión del manifiesto de configuración. MODE 2 (L2/L3) para análisis dinámico de comportamiento en emulador, intercepción de tráfico y bypass de protecciones con autorización granular previa.

## WHAT TO INSPECT
- Configuración del manifiesto: `AndroidManifest.xml` (Android) e `Info.plist` (iOS).
- Permisos solicitados al sistema operativo y componentes exportados (Activities, Services, Providers).
- Almacenamiento local sensible: SharedPreferences (Android), UserDefaults (iOS), bases de datos SQLite locales desprotegidas.
- Seguridad en WebViews: habilitación de JavaScript, interfaces nativas expuestas (`addJavascriptInterface`).
- Deep Links e Intent Filters: validación de URLs de entrada y esquemas personalizados.
- Seguridad en Red: Network Security Config (Android) y App Transport Security (iOS) para tráfico claro.
- Criptografía y protección: uso de Keychain/Keystore, firmas de paquetes, protecciones anti-depuración y anti-root/jailbreak.

## HOW TO INSPECT
1. **Descompilación Estática (L1)**: Usar JADX-GUI para abrir el APK y revisar código descompilado.
2. **Auditoría de Permisos (L1)**: Buscar permisos innecesarios (p.ej., `READ_EXTERNAL_STORAGE`, `ACCESS_FINE_LOCATION`) y componentes exportados sin restricciones de permisos.
3. **Análisis de Archivos Locales (L2)**: Ejecutar en emulador, realizar operaciones de login y comprobar si los archivos generados en `/data/data/<package_name>` contienen PII o tokens expuestos.
4. **Intercepción TLS (L2)**: Validar si la aplicación detecta correctamente y bloquea conexiones cuando el proxy interceptor inyecta un certificado raíz no confiable (comprobación de SSL Pinning).

## SECURITY CONDITIONS
- Permisos limitados estrictamente a la funcionalidad necesaria de la aplicación.
- Componentes de Android no exportados por defecto (`android:exported="false"`), a menos que sea estrictamente necesario.
- Toda información confidencial almacenada en Keychain (iOS) o mediante EncryptedSharedPreferences/Keystore (Android).
- Comunicaciones claras HTTPS deshabilitadas globalmente (cleartext traffic = false).
- SSL Pinning implementado para endpoints de producción críticos.
- Deshabilitación de interfaces de depuración en compilaciones de producción (`android:debuggable="false"`).

## WEAKNESS INDICATORS
- Componentes críticos exportados accesibles por cualquier aplicación local sin permisos.
- Almacenamiento de tokens OAuth, contraseñas o claves simétricas en archivos XML de SharedPreferences planos.
- Uso de `WebView.getSettings().setJavaScriptEnabled(true)` junto con interfaces de puente nativo vulnerables.
- Inclusión del flag `android:usesCleartextTraffic="true"` en la configuración de red.
- Falta de validación de orígenes en los esquemas de Deep Links que permita secuestro de parámetros.

## FALSE POSITIVE CONSIDERATIONS
- **Compiladores Híbridos (Flutter/React Native)**: JADX puede no mostrar el código lógico principal ya que este se encuentra compilado en librerías nativas (.so) o bundles de JS. Requerirá inspección en el bundle respectivo.
- **Parámetros Ofuscados**: Valores sospechosos en SharedPreferences que resulten ser cadenas cifradas o hashes irreversibles.

## EVIDENCE TO COLLECT
- Fragmento del archivo `AndroidManifest.xml` o `Info.plist`.
- Captura de pantalla o volcado de la base de datos SQLite desprotegida.
- Configuración de red (`network_security_config.xml`).
- Traza de descompilación del código Java/Swift vulnerable.

## RISK CONSIDERATIONS
- Exposición de datos de usuario en dispositivos perdidos o comprometidos (root/jailbreak).
- Ejecución de comandos arbitrarios a través de WebViews inseguras con bypasses de sandboxing.
- Intercepción de comunicaciones móviles en redes Wi-Fi públicas si falta SSL Pinning o verificación de TLS.

## FRAMEWORK MAPPING GUIDANCE
- OWASP MASVS: MASVS-STORAGE (Almacenamiento), MASVS-NETWORK (Red), MASVS-PLATFORM (Interacción con SO), MASVS-CODE (Calidad de Código).
- OWASP MASTG (Mobile Application Security Testing Guide).
- CWE: CWE-200 (Exposure of Sensitive Information), CWE-912 (Hidden Functionality).

## TOOL OPTIONS
- Herramientas Estáticas: MobSF (Mobile Security Framework), JADX, APKTool, class-dump-z.
- Herramientas Dinámicas (L2): Frida, Objection, Drozer, Wireshark, Burp Suite.

## PROCEDENCIA DE EVIDENCIA DINÁMICA

El indicador `DECRYPTED_STORAGE_DATABASE_FOUND` (o similar en la lógica del check) NO debe tratarse de
forma implícita como evidencia real:

- Si el check se ejecutó y observó la condición real → evidencia REAL OBSERVATION.
- Si el flag es un placeholder/predeterminado en la lógica (sin ejecución real de emulador/workflow) →
  NO sustenta SAFE ni CONFIRMED: el dato es `DECREE SIMULATION / CAPABILITY_LIMITATION`. Clasificar
  según `rules/classification.md` (CAPABILITY_LIMITATION / NEEDS_VALIDATION) y NO declarar
  SAFE_CONDITION SIN activación real.
- Basado en `rules/evidence.md` (EVIDENCE PROVENANCE).

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Fallo de almacenamiento local verificado.
- SC-04 ACCOUNT IMPACT: Bloqueo de la cuenta de pruebas en el dispositivo de testing móvil.
- SC-11 CREDENTIAL BOUNDARY: Requerimiento de usar cuentas de producción reales en el dispositivo físico.

## OUTPUT
- Análisis del perfil móvil (permisos, dependencias y seguridad base).
- Registro de vulnerabilidades identificadas según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
