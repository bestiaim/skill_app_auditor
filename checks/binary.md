# Check — Binary Analysis (PE/ELF)

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar las propiedades de seguridad de archivos binarios ejecutables e identificar la presencia o ausencia de mitigaciones a nivel de compilador y runtime (p.ej. ASLR, DEP/NX, Stack Canaries), dependencias inseguras, importaciones peligrosas y firmas digitales.

## APPLICABILITY
Archivos ejecutables de Windows (PE - .exe, .dll), Linux (ELF) y binarios de macOS.

## PREREQUISITES
1. Acceso a los archivos binarios compilados objeto de la auditoría.
2. Herramientas de análisis estático de binarios (p.ej. bincheck, rabin2, dumpbin, checksec).
3. Entorno de análisis seguro aislado (sandbox) si se requiere inspección dinámica.

## DEFAULT MODE
MODE 1 (L0/L1) limitado estrictamente a análisis estático de cabeceras de binarios, firmas digitales e importaciones. NUNCA ejecutar binarios no autorizados. MODE 2 (L2/L3) para análisis dinámico interactivo en sandbox controlado con autorización previa explíctia.

## WHAT TO INSPECT
- Mitigaciones de compilador: ASLR (Address Space Layout Randomization), DEP/NX (Data Execution Prevention), SafeSEH, CFG (Control Flow Guard), Stack Canaries/GS.
- Importaciones de funciones peligrosas (p.ej., `strcpy`, `system`, `strcat`, `VirtualAlloc`).
- Firmas digitales y certificados de integridad del código.
- RPATH y RUNPATH configurados en binarios ELF (riesgo de secuestro de librerías).
- Secciones de memoria con permisos de escritura y ejecución simultáneos (W^X violation).
- Cadenas de texto embebidas (cadenas de depuración, rutas internas, secretos hardcodeados).

## HOW TO INSPECT
1. **Análisis de Cabeceras Estáticas (L1)**: Utilizar comandos como `checksec` para Linux ELF o `Get-PESecurity` para Windows PE para validar mitigaciones.
2. **Revisión de Importaciones (L1)**: Ejecutar `rabin2 -i` u `readelf -d` para auditar librerías compartidas cargadas.
3. **Análisis de RPATH/RUNPATH (L1)**: Confirmar que no contengan directorios relativos (como `.`) o rutas de escritura pública.
4. **Inspección de Cadenas de Texto (L1)**: Usar la utilidad `strings` para buscar URLs, credenciales o rutas locales sensibles en el binario.

## SECURITY CONDITIONS
- DEP/NX y ASLR habilitados en todos los binarios y sus dependencias (DLLs/SO).
- Stack Canaries activos en funciones con buffers de pila.
- Todas las firmas digitales son válidas, vigentes y de confianza.
- RPATH/RUNPATH ausentes o limitados a directorios seguros del sistema de solo lectura.
- Sin funciones inseguras de manejo de memoria (`strcpy`, `sprintf`).

## WEAKNESS INDICATORS
- Binarios compilados sin soporte para DEP/NX o ASLR (Dynamic Base deshabilitado).
- Sección `.text` u otras con permisos de escritura y ejecución.
- Presencia de RPATH apuntando a directorios temporales o de usuario (`/tmp`, `/home`).
- Firma digital ausente o corrupta.
- Referencias directas a llamadas del sistema de ejecución de comandos sin sanitizar.

## FALSE POSITIVE CONSIDERATIONS
- **Compiladores Específicos**: Algunos lenguajes (como Go u Rust compilados estáticamente) pueden no mostrar mitigaciones PE de la misma forma que C/C++ pero implementan protecciones de memoria en runtime. Validar según el runtime del lenguaje.
- **Librerías de Terceros no Críticas**: Componentes externos de legado sin ASLR que se ejecutan en procesos aislados de bajo privilegio.

## EVIDENCE TO COLLECT
- Salida textual de herramientas de verificación (`checksec`, `dumpbin`).
- Detalles del certificado de firma digital.
- Listado de funciones importadas sospechosas con direcciones virtuales.

## RISK CONSIDERATIONS
- Explotación de corrupción de memoria (Buffer Overflow) que resulte en Ejecución Remota de Código (RCE).
- Secuestro de DLL/Librería compartida debido a búsquedas en rutas relativas configuradas.

## FRAMEWORK MAPPING GUIDANCE
- OWASP ASVS: NOT APPLICABLE (Only applicable to Web. Use CIS Controls, CWE, or NIST SSDF instead).
- CWE: CWE-120 (Buffer Overflow), CWE-427 (Uncontrolled Search Path Element), CWE-733 (Compiler Optimization Problems).
- CAPEC: CAPEC-47 (Buffer Overflow), CAPEC-471 (DLL Hijacking).

## TOOL OPTIONS
- Herramientas Estáticas: `checksec.sh`, `rabin2` (Radare2), `dumpbin.exe`, `PEview`, `strings`.
- Herramientas de Firma: `signtool.exe` (Windows), `codesign` (macOS).

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Ausencia de mitigaciones de memoria confirmada estáticamente.
- SC-09 SCOPE BOUNDARY: Acceso a librerías del sistema operativo fuera del ámbito de auditoría.
- SC-12 TECHNIQUE ESCALATION: Intento de depuración activa (`gdb`, `x64dbg`) en runtime sin aprobación.

## OUTPUT
- Listado detallado de binarios auditados y su estado de protección.
- Informe de riesgos de corrupción de memoria.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
