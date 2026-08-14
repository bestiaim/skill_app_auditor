# Audit State Machine

Define los estados globales por los que transita la auditoría y sus transiciones autorizadas.

## Estados Globales
- **INITIALIZED**: Auditoría creada con inputs iniciales.
- **CLASSIFIED**: Perfil de aplicación inferido.
- **SCOPED**: Límites de la auditoría definidos y autorizados.
- **MODE1_ACTIVE**: Ejecución de análisis pasivo/estático (L0/L1) activa.
- **MODE1_COMPLETE**: Análisis estático completado y hallazgos preliminares registrados.
- **MODE2_PROPOSED**: Propuesta de análisis activo generada y enviada para autorización.
- **WAITING_AUTHORIZATION**: Esperando decisión del humano.
- **MODE2_ACTIVE**: Ejecución de pruebas dinámicas/activas autorizadas en progreso.
- **ANALYSIS_COMPLETE**: Finalización de todas las pruebas técnicas.
- **REMEDIATION_PROPOSED**: Propuestas de mitigación redactadas para los hallazgos confirmados.
- **WAITING_REMEDIATION_AUTHORIZATION**: Esperando aprobación para cambios.
- **REMEDIATION_ACTIVE**: Modificación de código/configuraciones autorizadas en progreso.
- **RETEST**: Validación técnica post-remediación activa.
- **COMPLETE**: Finalización formal con reportes generados.
- **PAUSED**: Pausa temporal de las actividades.
- **STOPPED**: Detención debido a una Stop Condition.
