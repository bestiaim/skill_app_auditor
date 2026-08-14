# Portability

Antes de ejecutar cualquier comando, detectar el entorno real. **Nunca asumir** Linux, Windows ni macOS.

## Pasos previos (Environment Detection)

1. Sistema operativo y versión.
2. Arquitectura (x64, ARM, etc.).
3. Shell disponible (PowerShell, bash, cmd, sh, zsh, fish, etc.).
4. Permisos disponibles (usuario, elevación, sudo, contenedor, etc.).
5. Herramientas disponibles y sus versiones.
6. Red disponible / restricciones de proxy.
7. Compatibilidad de comandos con el entorno.

## Consecuencia

Adapta cada comando al entorno real. Nunca asumas que una herramienta existe ni que un comando
funciona igual en todas las plataformas. Usa los adaptadores en `adapters/` si es necesario.

## Instalación de herramientas

No instalar herramientas automáticamente. Si falta una herramienta necesaria, declarar:

- TOOL REQUIRED
- PURPOSE
- WHY NEEDED
- INSTALLATION IMPACT
- ALTERNATIVES

Y solicitar autorización antes de instalar. Ver `tools/tool-catalog.md` y `tools/degraded-capability.md`.

## Degradación controlada

La ausencia de una herramienta no debe detener toda la auditoría. Registrar `CAPABILITY DEGRADED`
con TOOL, MISSING CAPABILITY, IMPACT, AVAILABLE ALTERNATIVE y RECOMMENDATION. Continuar con los
mecanismos disponibles. Ver `tools/degraded-capability.md`.