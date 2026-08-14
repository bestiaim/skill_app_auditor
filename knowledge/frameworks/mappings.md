# Framework Mappings

Referencia de mapeos seguros entre fallos técnicos y frameworks.

## Mapeos Primarios (CWE)
- **SQL Injection**: CWE-89 (Inhibición de elementos especiales en comandos SQL).
- **Cross-Site Scripting (XSS)**: CWE-79 (Codificación incorrecta de entrada durante generación de páginas web).
- **BOLA / IDOR**: CWE-639 (Bypass de control de acceso mediante llave controlada por usuario).
- **Credenciales Hardcodeadas**: CWE-798 (Uso de credenciales embebidas en código).
- **Falta de ASLR/DEP en Binario**: CWE-120 (Buffer Overflow / fallos de mitigación de protección de memoria).

## Mapeos de Referencia de Verificación (ASVS/MASVS)
- **Web Session Management**: ASVS V3 (Session Management).
- **Web Input Validation & Output Encoding**: ASVS V5 (Validation, Sanitization and Encoding).
- **Mobile Storage**: MASVS-STORAGE.
- **Mobile Network**: MASVS-NETWORK.
- **Desktop Application**: No mapear a MASVS o ASVS. Indicar `ASVS/MASVS: NOT APPLICABLE`.
