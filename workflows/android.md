# Workflow — Android Security Audit

Auditoría de seguridad para paquetes de aplicaciones móviles Android (APK/AAB).

> Ref: workflows/android.md
> STATUS: SPECIALIZED

## Fase 1 — Análisis Estático de Manifiesto y Código (MODE 1 - L0/L1)
- Descompilar el paquete APK mediante JADX o APKTool.
- Cargar check `mobile.md`.
- Inspeccionar `AndroidManifest.xml` buscando permisos excesivos y componentes con `android:exported="true"`.
- Auditar en código fuente el uso de APIs de almacenamiento (SharedPreferences, SQLite) y WebViews.
- Revisar `network_security_config.xml` buscando políticas de tráfico en texto claro permitidas.

## Fase 2 — Análisis Dinámico en Entorno Aislado (MODE 2 - L2/L3)
- Con autorización, instalar el APK en un emulador de pruebas controlado.
- Monitorear el comportamiento local de la aplicación en el directorio `/data/data/<package_name>`.
- Comprobar la resiliencia del sistema de red intentando interceptar tráfico HTTPS (comprobación de SSL Pinning).
- Utilizar scripts de Frida para inspeccionar variables en memoria bajo autorización explícita.

## Fase 3 — Documentación de Hallazgos
- Registrar hallazgos con líneas de código vulnerables descompiladas.
- Clasificar los fallos según el estándar OWASP MASVS/MASTG.
