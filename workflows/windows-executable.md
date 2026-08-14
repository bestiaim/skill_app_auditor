# Workflow — Windows Executable Security Audit

Auditoría de archivos ejecutables y librerías dinámicas de Windows (PE).

> Ref: workflows/windows-executable.md
> STATUS: SPECIALIZED

## Fase 1 — Análisis Estático de Cabeceras (MODE 1 - L0/L1)
- Cargar checks `binary.md` and `desktop.md`.
- Analizar cabeceras PE utilizando herramientas como `dumpbin` o `Get-PESecurity`.
- Validar la presencia de mitigaciones del compilador: DEP/NX, ASLR, GS (Stack Canaries), SafeSEH y CFG.
- Auditar la validez de las firmas digitales y certificados del ejecutable.
- Buscar strings confidenciales harcodeadas y rutas internas en la sección de datos.

## Fase 2 — Comportamiento en Runtime (MODE 2 - L2/L3)
- Con autorización, ejecutar el binario en un sandbox limpio aislado de Windows.
- Monitorear los accesos al sistema de archivos local, llaves de Registro modificadas e IPC.
- Auditar la seguridad del cargador de librerías para mitigar secuestro de DLLs (DLL Hijacking).

## Fase 3 — Informe Final
- Detallar las mitigaciones de memoria faltantes y su riesgo.
- Registrar hallazgos estructurados según `templates/finding.md`.
