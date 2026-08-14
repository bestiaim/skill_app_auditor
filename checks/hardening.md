# Check — Hardening and Best Practices

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar el cumplimiento de las guías de hardening (robustecimiento) y buenas prácticas en los servidores, contenedores y entornos de ejecución de la aplicación, distinguiendo claramente entre vulnerabilidades confirmadas y oportunidades de robustecimiento.

## APPLICABILITY
Servidores del sistema operativo, contenedores Docker, servidores de aplicaciones y entornos de staging/producción.

## PREREQUISITES
1. Guías de hardening adoptadas por la organización (CIS Benchmarks).
2. Configuraciones de sistema operativo y servicios (SSH, DNS, Docker daemon).
3. Acceso a reportes de escaneo de infraestructura de staging.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático de guías de configuración, linters de políticas y análisis pasivo. MODE 2 (L2/L3) para validar configuraciones locales mediante scripts de auditoría interna (con autorización).

## WHAT TO INSPECT
- Configuración de SSH: Deshabilitar login de root, forzar autenticación por llave pública, algoritmos seguros de intercambio de claves.
- Permisos del Docker Daemon y configuraciones de red por defecto.
- Políticas de control de acceso local (Sudoers, SELinux, AppArmor).
- Configuración del DNS: Implementación de cabeceras de registro de seguridad DNSSEC, SPF, DKIM, DMARC.
- Deshabilitación de servicios innecesarios en el sistema operativo host (p.ej., FTP, RPC).
- Separación entre vulnerabilidades directas y mejores prácticas de configuración.

## HOW TO INSPECT
1. **Auditoría SSH (L1)**: Revisar el archivo `/etc/ssh/sshd_config` confirmando directivas como `PermitRootLogin no`.
2. **Revisión de Servicios Activos (L1/L2)**: Validar los servicios del sistema que se inician por defecto en el host de ejecución de la aplicación.
3. **Clasificación de Hallazgos (L1)**: Clasificar de manera estricta cada hallazgo utilizando la taxonomía: VULNERABILITY (explotable), CONFIGURATION WEAKNESS (configuración subóptima), HARDENING OPPORTUNITY (robustecimiento recomendado) o BEST PRACTICE (estándar de la industria sin impacto directo inmediato).

## SECURITY CONDITIONS
- Acceso SSH permitido únicamente por llaves de seguridad autorizadas.
- Servicios locales y puertos reducidos exclusivamente al mínimo requerido para el servicio.
- Registro DNS con directivas SPF/DMARC configuradas adecuadamente para mitigar spoofing.
- Docker daemon configurado para restringir el acceso remoto no autenticado al puerto API.

## WEAKNESS INDICATORS
- Configuración de SSH permitiendo autenticación por contraseña y login del usuario root.
- Presencia de servicios obsoletos (p.ej., `telnetd`) activos en el servidor de aplicación.
- Falta de perfiles de AppArmor o SELinux en entornos Linux que requieran alta seguridad.

## FALSE POSITIVE CONSIDERATIONS
- **Controles Compensatorios**: Configuraciones locales no aplicadas en la máquina virtual debido a que esta se encuentra detrás de un firewall de red muy restrictivo de la nube que bloquea todo acceso de puertos.

## EVIDENCE TO COLLECT
- Contenido de archivos de configuración del sistema (`sshd_config`, `/etc/resolv.conf`).
- Listado de servicios del sistema activos y puertos de escucha.
- Fragmentos de la configuración del Docker Daemon.

## RISK CONSIDERATIONS
- Aumento de la superficie de ataque del host facilitando la propagación lateral tras comprometerse la app.
- Ataques de suplantación de identidad (Phishing/Spoofing) si faltan controles de correo DNS.

## FRAMEWORK MAPPING GUIDANCE
- CIS Benchmarks para el sistema operativo y servidor específico.
- OWASP Top 10: A05:2021-Security Misconfiguration.
- CWE: CWE-16 (Configuration Problems).

## TOOL OPTIONS
- Herramientas locales: `lynis` (Linux audit), `Docker Bench for Security`.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Oportunidad de hardening identificada estáticamente en los archivos de configuración.
- SC-09 SCOPE BOUNDARY: Acceso a servidores de infraestructura de red compartida fuera del scope.

## OUTPUT
- Reporte detallado de robustecimiento del sistema con priorización CIS.
- Recomendaciones según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
