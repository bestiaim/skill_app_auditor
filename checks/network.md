# Check — Network Security

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar la exposición de red de la aplicación, configuraciones de puertos, interfaces de escucha, protocolos de comunicación seguros, validez de certificados y segmentación de tráfico de red.

## APPLICABILITY
Cualquier aplicación expuesta en red o que realice llamadas de comunicación sobre sockets TCP/IP.

## PREREQUISITES
1. Listado de puertos autorizados a estar abiertos.
2. Archivos de configuración de red y sockets de la aplicación.
3. Herramientas de escaneo de puertos seguras.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis estático de configuraciones de red, puertos de escucha definidos y certificados TLS. MODE 2 (L2/L3) para escaneo pasivo y activo de red limitado a los hosts del scope (con autorización granular).

## WHAT TO INSPECT
- Puertos e interfaces de escucha (escuchar en `127.0.0.1` vs `0.0.0.0` - todas las interfaces).
- Protocolos en uso: Deshabilitar protocolos claros o inseguros (HTTP, FTP, Telnet).
- Configuración de TLS y algoritmos de intercambio de claves.
- Interfaces administrativas expuestas al exterior (p.ej., SSH, RDP, consolas web).
- Suposiciones de confianza en red local (tratar la red interna como insegura).

## HOW TO INSPECT
1. **Auditoría de Interfaces (L1)**: Buscar en los archivos de configuración si la aplicación se enlaza a `0.0.0.0` exponiendo puertos internos al exterior.
2. **Revisión de TLS (L1)**: Validar la configuración del servidor web o balanceador para asegurar que las versiones antiguas de SSL/TLS estén desactivadas.
3. **Escaneo de Puertos Limitado (L2)**: Ejecutar un escaneo TCP de bajo impacto contra el endpoint del scope para verificar puertos inesperados abiertos.

## SECURITY CONDITIONS
- Servicios internos (como bases de datos o caché de redis) escuchan exclusivamente en la interfaz local (`localhost`) o red privada interna.
- Todo canal de comunicación externo e interno sensible cifrado mediante TLS 1.2 o superior.
- Sin protocolos heredados inseguros activos.
- Acceso a consolas de administración restringido a nivel de red (VPN, allowlists de IP).

## WEAKNESS INDICATORS
- Enlace de bases de datos directamente a la interfaz pública `0.0.0.0`.
- Canales de red que transmitan credenciales u datos confidenciales sobre HTTP plano.
- Puertos de depuración (p.ej., JDWP para Java, debugger de Node.js) expuestos al exterior.
- Uso de certificados TLS autofirmados o expirados en entornos de producción.

## FALSE POSITIVE CONSIDERATIONS
- **Firewall Externo**: Puertos abiertos en la máquina pero bloqueados efectivamente a nivel de firewall de red perimetral o grupos de seguridad cloud.
- **Tráfico Interno Aislado**: Uso de protocolos sencillos (HTTP sin TLS) en comunicaciones internas dentro de un contenedor aislado con seguridad perimetral estricta.

## EVIDENCE TO COLLECT
- Salida del listado de sockets abiertos (`netstat`, `ss`, `lsof`).
- Archivos de configuración del servidor web (nginx.conf, httpd.conf).
- Resultados de análisis de puertos y suites de cifrado.

## RISK CONSIDERATIONS
- Acceso no autorizado a interfaces administrativas.
- Ataques de Man-in-the-Middle (MitM) si las comunicaciones de red carecen de cifrado.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A05:2021-Security Misconfiguration.
- OWASP ASVS: Sección 9 (Communications Security).
- CWE: CWE-319 (Cleartext Transmission of Sensitive Information).

## TOOL OPTIONS
- Herramientas de Red: `nmap` (con autorización), `netstat`, `ss`.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Puerto administrativo expuesto sin control verificado de configuración.
- SC-03 SERVICE DEGRADATION: Alta carga en el servicio por escaneos de red concurrentes.
- SC-09 SCOPE BOUNDARY: Escaneo que accidentalmente alcance subredes de terceros.

## OUTPUT
- Mapa de exposición de puertos de red.
- Hallazgos de red documentados según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
