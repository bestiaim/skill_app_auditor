# Workflow — macOS Application Audit

Auditoría de seguridad para ejecutables y paquetes de aplicación macOS (App bundles / DMG).

> Ref: workflows/macos-application.md
> STATUS: SPECIALIZED

## Fase 1 — Análisis Estático de Paquete (MODE 1 - L0/L1)
- Analizar el archivo de configuración `Info.plist` y los derechos de ejecución (Entitlements).
- Verificar el estado de la firma del código (Code signing) utilizando el comando `codesign`.
- Auditar las mitigaciones del binario compilado (PIE, Stack Canaries, ARC).

## Fase 2 — Comportamiento y Aislamiento (MODE 2 - L2)
- Con autorización, ejecutar la aplicación y comprobar si respeta el sandbox del sistema operativo macOS.
- Monitorear el almacenamiento de llaves y credenciales en el Keychain local.

## Fase 3 — Reporte de Auditoría
- Documentar riesgos de seguridad identificados.
