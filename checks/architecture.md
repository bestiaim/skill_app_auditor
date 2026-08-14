# Check — Architecture and Threat Modeling

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar el diseño arquitectónico de la aplicación, diagramas de flujo de datos, fronteras de confianza, segregación de privilegios y controles de defensa en profundidad para validar la resiliencia estructural de la solución de seguridad.

## APPLICABILITY
Aplicable al diseño global y arquitectura técnica del sistema auditado.

## PREREQUISITES
1. Diagramas de arquitectura técnica y diagramas de flujo de datos (DFD).
2. Modelo de amenazas (Threat Model) existente si aplica.
3. Entrevistas o documentación técnica del diseño de seguridad.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de documentación, especificaciones, código de ruteo y fronteras de confianza. MODE 2 no aplica en este check de diseño abstracto.

## WHAT TO INSPECT
- Fronteras de confianza (Trust Boundaries) bien definidas en los flujos de datos.
- Principio de defensa en profundidad (controles redundantes en capas).
- Segregación de componentes críticos (aislamiento de base de datos y procesamiento de pago).
- Manejo seguro del estado de la aplicación.
- Flujos de autenticación e identidad entre microservicios.

## HOW TO INSPECT
1. **Identificar Fronteras de Confianza (L0/L1)**: Trazar en el diagrama de arquitectura y código los puntos donde los datos cruzan desde entornos menos confiables (p.ej. navegador del usuario) a más confiables (base de datos interna).
2. **Auditoría de Aislamiento (L1)**: Verificar si la arquitectura expone directamente componentes internos de backend al tráfico público de internet.
3. **Revisión de Controles en Capas (L1)**: Confirmar que la validación de datos no se confíe únicamente a un solo punto (p.ej. validar entrada en el frontend y en la base de datos).

## SECURITY CONDITIONS
- Las fronteras de confianza están claramente delimitadas por gateways o firewalls internos.
- Los microservicios aplican autenticación mutua (mTLS) o validación de tokens en cada llamada interna.
- Los componentes de almacenamiento de datos están aislados en subredes privadas.
- El diseño contempla fallos de componentes individuales sin comprometer todo el sistema.

## WEAKNESS INDICATORS
- Diseño monolítico expuesto sin capas de seguridad intermedias.
- Confianza implícita en la red interna (ausencia de autenticación entre microservicios).
- Almacenamiento directo de datos de pago o altamente confidenciales en el servidor web público.

## FALSE POSITIVE CONSIDERATIONS
- **Microservicios Unidos en Red Virtual**: Ausencia de cifrado mTLS interno justificada por el uso de canales de red virtual (VPC) estrictamente aislados con reglas de seguridad rígidas.

## EVIDENCE TO COLLECT
- Diagramas de arquitectura del sistema o especificaciones de red.
- Código de enrutamiento y filtros del API Gateway.
- Documento de Threat Model de la aplicación.

## RISK CONSIDERATIONS
- Compromiso general del sistema si falla un solo control debido a un diseño plano sin segmentación.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A04:2021-Insecure Design.
- OWASP ASVS: Sección 1 (Architecture, Design and Threat Modeling).
- CWE: CWE-1188 (Insecure Default Initialization of Resource).

## TOOL OPTIONS
- Herramientas de Threat Modeling: OWASP Threat Dragon, Microsoft Threat Modeling Tool.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Defecto arquitectónico grave identificado en los diagramas de diseño o código de red.

## OUTPUT
- Evaluación detallada de la arquitectura de seguridad y modelo de amenazas.
- Recomendaciones de diseño y mitigaciones estructurales.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
