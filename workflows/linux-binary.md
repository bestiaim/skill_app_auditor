# Workflow — Linux Binary Security Audit

Auditoría de ejecutables y librerías dinámicas de Linux (ELF).

> Ref: workflows/linux-binary.md
> STATUS: SPECIALIZED

## Fase 1 — Inspección Estática ELF (MODE 1 - L0/L1)
- Cargar check `binary.md`.
- Ejecutar `checksec` para auditar protecciones NX, PIE, stack canaries, RELRO y FORTIFY.
- Analizar importaciones de funciones compartidas y directivas RPATH/RUNPATH en el binario.
- Extraer cadenas de texto en busca de información de depuración o credenciales expuestas.

## Fase 2 — Auditoría Dinámica (MODE 2 - L2/L3)
- Con autorización, ejecutar el ELF en un entorno Linux aislado (Docker temporal o máquina virtual).
- Monitorear llamadas al sistema mediante `strace` para registrar interacciones con el sistema de archivos y red.
- Validar permisos del ejecutable (como SUID/SGID activos) que faciliten elevaciones de privilegios.

## Fase 3 — Reporte
- Registrar fallos y mitigaciones faltantes en formato `templates/finding.md`.
