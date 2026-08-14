# Audit Data Model

Modelo de datos canónico para mantener la coherencia transversal de evidencias y reportes.

## Esquema Canónico de Hallazgo (Finding)
- **ID**: Identificador único secuencial o UUID.
- **TITLE**: Título descriptivo y técnico del hallazgo.
- **STATUS**: Estado actual del hallazgo (p.ej. OPEN, CONFIRMED, FALSE_POSITIVE, REMEDIATED).
- **CONFIDENCE**: Nivel de confianza técnica (CONFIRMED, HIGH, MEDIUM, LOW).
- **APPLICATION**: Tipo de aplicación e identificador.
- **COMPONENT**: Componente o módulo específico vulnerable.
- **LOCATION**: Archivo, línea, endpoint o sección de memoria.
- **EVIDENCE**: Lista de IDs de evidencias asociadas.
- **ROOT CAUSE**: Causa raíz técnica.
- **CWE**: Identificador de debilidad primario (obligatorio).
- **CVE**: Identificador de vulnerabilidad conocida (si aplica).
- **CVSS**: Vector CVSS calificado si se dispone de métricas de base.
- **REMEDIATION**: Propuesta de cambio asociada.
- **RETEST**: Método de retest y resultado.
