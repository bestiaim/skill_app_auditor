# Check — Updates and Patching

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar el ciclo de vida de parches de la aplicación, del sistema operativo base, servidores de soporte e imágenes de contenedores para garantizar la aplicación oportuna de parches de seguridad y actualizaciones de dependencias críticas.

## APPLICABILITY
Entornos de ejecución, servidores host, librerías de soporte e imágenes de contenedores utilizadas por la aplicación.

## PREREQUISITES
1. Listado de versiones del software del sistema operativo y de los servidores web/aplicaciones.
2. Historial de actualizaciones aplicadas recientemente.
3. Configuración del pipeline de actualización del sistema de producción.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de versiones estáticas, inspección de dependencias de sistema y revisión de políticas. MODE 2 no aplica en este check.

## WHAT TO INSPECT
- Versiones de sistema operativo host y de los paquetes instalados.
- Versiones del servidor web (Nginx, Apache) y bases de datos.
- Políticas de escaneo automático de parches ausentes en el host.
- Programación periódica de mantenimiento de parches y parches de emergencia.

## HOW TO INSPECT
1. **Comprobación de Versiones (L1)**: Consultar en el servidor o imagen las versiones actuales mediante comandos del sistema (p.ej., `nginx -v`, `cat /etc/os-release`).
2. **Contraste de Vulnerabilidades (L1)**: Contrastar las versiones identificadas con la base de datos de CVEs activos para identificar parches faltantes.
3. **Auditoría de Automatización (L1)**: Verificar si el sistema de despliegue automatiza el reemplazo de imágenes antiguas por versiones actuales de parches de seguridad de la base de datos.

## SECURITY CONDITIONS
- Los servidores web y bases de datos se actualizan de forma automática ante parches de seguridad críticos.
- Imágenes de contenedores regeneradas periódicamente usando la última versión estable oficial del proveedor de la imagen base.
- Plan establecido de parches de emergencia para mitigar exploits del tipo Zero-Day.

## WEAKNESS INDICATORS
- Uso de versiones del sistema operativo o servidores web declaradas al Final de su Vida Útil (EOL) sin soporte de parches.
- Servidor web con vulnerabilidades conocidas y exploits públicos activos sin actualizar desde hace más de 12 meses.
- Ausencia de procesos automatizados de actualización de parches del sistema operativo.

## FALSE POSITIVE CONSIDERATIONS
- **Parches Backportados**: Versiones de paquetes (especialmente en distribuciones Linux estables como Debian o RHEL) que conservan el número de versión anterior pero han recibido los parches de seguridad de forma manual (Backporting). Verificar la firma del paquete exacto.

## EVIDENCE TO COLLECT
- Versión reportada del paquete de software del sistema operativo o del servidor.
- Salida del comando de actualización (`apt list --upgradable`).
- Capturas de pantalla o logs de los jobs del pipeline de parches.

## RISK CONSIDERATIONS
- Explotación directa de fallos conocidos a nivel de infraestructura para comprometer el servidor web (RCE a nivel de SO).

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A06:2021-Vulnerable and Outdated Components.
- OWASP ASVS: Sección 14 (Configuration).
- CWE: CWE-937 (OWASP Top 10 2013: Using Components with Known Vulnerabilities).

## TOOL OPTIONS
- Herramientas locales: `apt-get`, `yum`, `trivy`.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Versión de software vulnerable identificada e integridad de versión contrastada.

## OUTPUT
- Informe detallado del nivel de actualización de los componentes.
- Recomendaciones de parches y actualización.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
