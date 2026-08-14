# Framework Selection Rules

Reglas operativas del motor de selección de frameworks.

## Árbol de Mapeo
1. **Debilidades**: Toda vulnerabilidad confirmada debe mapear a un **CWE** específico de nivel base o variante (p.ej. CWE-89 para SQL Injection en lugar de CWE-20 genérico si el flujo es inyección).
2. **Vulnerabilidades de Terceros**: Usar **CVE** únicamente cuando se demuestre correspondencia exacta de producto, versión, y alcanzabilidad (Reachability).
3. **Escenarios de Ataque**: Usar **CAPEC** solo para ilustrar el mecanismo técnico de explotación.
4. **ATT&CK de Adversarios**: Usar **ATT&CK** únicamente para describir la fase posterior de explotación (p.ej., elevación de privilegios T1068 o volcado de credenciales T1003). Nunca usarlo para catalogar la inyección web en sí misma.
5. **Requisitos de Verificación**:
   - Web -> **ASVS**
   - API -> **OWASP API Security**
   - Móvil (Android/iOS) -> **MASVS**
   - Escritorio (Desktop/Binarios) -> **CWE / CIS Controls** (MASVS/ASVS son **NOT APPLICABLE**).
6. **Severidad y Riesgo**:
   - Severidad Técnica -> **CVSS Vector** (Base Score).
   - Riesgo Organizacional -> Decisión contextual humana basándose en impacto comercial, exposición y controles compensatorios.
