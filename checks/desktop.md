# Check — Desktop Application

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar la postura de seguridad de aplicaciones de escritorio (Windows, Linux, macOS), enfocándose en el almacenamiento local de credenciales, comunicaciones por red protegidas, mecanismos de actualización segura, uso de IPC y privilegios requeridos.

## APPLICABILITY
Aplicaciones cliente de escritorio nativas (C/C++, .NET, Java) o híbridas (Electron, Tauri).

## PREREQUISITES
1. Paquete instalador de la aplicación (.msi, .deb, .dmg) o directorio de instalación completo.
2. Acceso a código fuente del instalador y de la aplicación principal.
3. Entorno de prueba limpio (máquina virtual) para auditar cambios en el sistema.

## DEFAULT MODE
MODE 1 (L0/L1) para inspeccionar instaladores, manifiestos, archivos locales de configuración, base de datos local y dependencias. MODE 2 (L2/L3) para auditar el comportamiento en tiempo de ejecución (IPC, sockets locales, llamadas a APIs del sistema) con autorización.

## WHAT TO INSPECT
- Almacenamiento local: Archivos de configuración, SQLite, Registry de Windows, Keychain/Keyring.
- Permisos y privilegios: Elevación automática (UAC en Windows, SUID en Linux), ejecución como Administrador/Root.
- Inter-Process Communication (IPC): Named pipes, sockets locales, llamadas D-Bus, puertos locales de escucha.
- Seguridad en Electron/Tauri: Aislamiento del contexto (Context Isolation), integración con Node.js, validación de sandbox.
- Mecanismo de actualización: Validación de firmas de paquetes de actualización y canales HTTPS.
- Validación de certificados TLS en llamadas externas.

## HOW TO INSPECT
1. **Auditoría de Almacenamiento (L1)**: Ejecutar la aplicación, realizar acciones comunes y buscar en `%APPDATA%`, `/var/lib` o bases de datos locales si se guardan tokens o credenciales en texto plano.
2. **Revisión de Privilegios (L1)**: Examinar el manifiesto del ejecutable buscando directivas `<requestedExecutionLevel level="requireAdministrator" />`.
3. **Configuración Electron (L1)**: Buscar en el código fuente de Electron la directiva `nodeIntegration: true` o `contextIsolation: false`.
4. **Monitoreo de Red (L2)**: Interceptar tráfico de red mediante proxy local para verificar si se ignoran alertas de certificados TLS autofirmados.

## SECURITY CONDITIONS
- Sin contraseñas, tokens de API o secretos de negocio almacenados en texto plano localmente.
- Privilegios mínimos requeridos para la ejecución (sin requerir elevación administrativa por defecto).
- Aislamiento de contexto y sandbox habilitados en arquitecturas basadas en Electron.
- Actualizaciones firmadas digitalmente y transmitidas exclusivamente sobre canales cifrados (TLS).
- Comunicaciones de red con validación estricta de certificados TLS (sin bypasses).

## WEAKNESS INDICATORS
- Almacenamiento de contraseñas de bases de datos o tokens OAuth en archivos `.ini` o `.json` planos.
- Named pipes configurados con permisos laxos de lectura/escritura para todos los usuarios locales (`Everyone`).
- Aplicación de escritorio Electron ejecutándose con `nodeIntegration: true`.
- Deshabilitación explícitamente de comprobación de certificados SSL/TLS en el código cliente.
- Ejecución de scripts o descargas no firmadas durante la actualización de la app.

## FALSE POSITIVE CONSIDERATIONS
- **Secretos Cifrados con API del SO**: Credenciales almacenadas localmente pero cifradas utilizando DPAPI (Data Protection API de Windows) o guardadas en el Keychain seguro.
- **Permisos de Administrador Requeridos**: Herramientas administrativas del sistema que justificadamente requieren elevación para funcionar.

## EVIDENCE TO COLLECT
- Contenido de archivos de configuración locales que contengan información sensible.
- Capturas de directivas del manifiesto del binario.
- Fragmentos de código de configuración de Electron o clientes HTTP.
- Configuración de permisos de Named Pipes o sockets de dominio local.

## RISK CONSIDERATIONS
- Elevación local de privilegios si un servicio de la aplicación corre como SYSTEM y tiene fallos de path traversal.
- Robo de identidad o robo de sesión si se extraen bases de datos de sesión locales desprotegidas.

## FRAMEWORK MAPPING GUIDANCE
- OWASP MASVS: NOT APPLICABLE (Only applicable to mobile platforms. Use CIS Controls or CWE instead).
- CWE: CWE-312 (Cleartext Storage of Sensitive Information), CWE-250 (Execution with Unnecessary Privileges), CWE-749 (Exposed Dangerous Method).
- CAPEC: CAPEC-242 (Credential Harvesting), CAPEC-471 (DLL Hijacking).

## TOOL OPTIONS
- Herramientas de Registro/Archivos: Process Monitor (Sysinternals), Regshot.
- Descompiladores: ILSpy (.NET), JD-GUI (Java), dnSpy.
- Análisis de IPC: PipeList, AccessChk.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Descubrimiento de almacenamiento inseguro de secretos en texto plano verificado.
- SC-02 UNEXPECTED STATE CHANGE: El instalador altera archivos críticos del sistema operativo fuera del directorio de la aplicación.
- SC-04 ACCOUNT IMPACT: Bloqueo de cuentas locales de prueba debido a pruebas de actualización repetitivas.

## OUTPUT
- Informe detallado de comportamiento local, almacenamiento e IPC.
- Recomendaciones de remediación para robustecimiento del cliente.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
