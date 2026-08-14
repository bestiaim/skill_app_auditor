# Workflow — iOS Security Audit

Auditoría de seguridad para paquetes de aplicaciones móviles iOS (IPA).

> Ref: workflows/ios.md
> STATUS: SPECIALIZED

## Fase 1 — Inspección Estática del Paquete (MODE 1 - L0/L1)
- Extraer y descompilar el paquete IPA mediante class-dump o desensambladores.
- Analizar el archivo `Info.plist` en busca de permisos solicitados y configuraciones de App Transport Security (ATS).
- Auditar el uso del Keychain seguro y configuraciones de almacenamiento local (`UserDefaults`).
- Identificar dependencias de librerías de terceros compiladas dentro del binario.

## Fase 2 — Análisis de Ejecución Dinámica (MODE 2 - L2/L3)
- Instalar en dispositivo de pruebas o simulador bajo autorización y control del analista.
- Verificar el almacenamiento local en el sandbox de la aplicación móvil.
- Interceptar tráfico mediante proxy de pruebas para validar políticas de red.

## Fase 3 — Reporte de Seguridad
- Mapear fallos contra OWASP MASVS y registrar la evidencia en `templates/finding.md`.
