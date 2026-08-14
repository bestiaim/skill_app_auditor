# Framework Registry

Registro oficial y canónico de marcos de referencia y taxonomías de seguridad utilizados por la Skill.

## 1. MITRE CWE (Common Weakness Enumeration)
- **PURPOSE**: Clasificación formal de debilidades de seguridad de software y hardware.
- **SCOPE**: Debilidades y fallos de código, diseño o configuración.
- **APPLICABLE TO**: Clasificación primaria de cualquier hallazgo de seguridad técnica.
- **NOT APPLICABLE TO**: Explotación detallada o amenazas a nivel de red (usar CAPEC/ATT&CK).
- **PRIMARY USE**: Mapeo primario obligatorio en todos los hallazgos.
- **OFFICIAL SOURCE**: https://cwe.mitre.org
- **VERSION**: v4.20
- **LAST VERIFIED**: 2026-08-11
- **LIMITATIONS**: No provee metodologías de test dinámico ni mitigaciones de bajo nivel específicas de plataformas.

## 2. MITRE CAPEC (Common Attack Pattern Enumeration and Classification)
- **PURPOSE**: Catálogo estructurado de patrones de ataque comunes empleados por los adversarios.
- **SCOPE**: Mecanismos de explotación de debilidades.
- **APPLICABLE TO**: Aportar contexto sobre cómo se puede explotar una debilidad de software.
- **NOT APPLICABLE TO**: Ausencias de parches o mejores prácticas organizacionales.
- **PRIMARY USE**: Contexto de ataque secundario opcional.
- **OFFICIAL SOURCE**: https://capec.mitre.org
- **VERSION**: v3.9
- **LAST VERIFIED**: 2026-08-11
- **LIMITATIONS**: No describe debilidades del código ni técnicas de post-explotación.

## 3. MITRE ATT&CK
- **PURPOSE**: Matriz de tácticas y técnicas de adversarios basada en observaciones reales.
- **SCOPE**: Comportamientos adversarios post-explotación (movimiento lateral, persistencia, etc.).
- **APPLICABLE TO**: Describir el impacto posterior de una explotación exitosa en infraestructura o hosts.
- **NOT APPLICABLE TO**: Vulnerabilidades del software o configuraciones de código individuales. **NOT USAR COMO CATÁLOGO DE VULNERABILIDADES**.
- **PRIMARY USE**: Contexto de escenario de ataque adversario secundario.
- **OFFICIAL SOURCE**: https://attack.mitre.org
- **VERSION**: v19.2
- **LAST VERIFIED**: 2026-08-11
- **LIMITATIONS**: Es una taxonomía de comportamiento táctico y no un catálogo de bugs.

## 4. OWASP Top 10
- **PURPOSE**: Categorización de los riesgos web más críticos.
- **SCOPE**: Seguridad de aplicaciones web.
- **APPLICABLE TO**: Concienciación y reporte a nivel gerencial.
- **NOT APPLICABLE TO**: APIs puras (usar OWASP API Top 10) o móviles (usar MASVS).
- **PRIMARY USE**: Categorización de severidad/riesgo.
- **OFFICIAL SOURCE**: https://owasp.org/www-project-top-ten/
- **VERSION**: 2021
- **LAST VERIFIED**: 2026-08-11
- **LIMITATIONS**: No es un estándar de requisitos técnicos completos.

## 5. OWASP ASVS (Application Security Verification Standard)
- **PURPOSE**: Requisitos de verificación técnica para seguridad en aplicaciones web.
- **SCOPE**: Diseño, desarrollo y testing de seguridad web.
- **APPLICABLE TO**: Definir condiciones seguras y controles técnicos de aplicaciones web.
- **NOT APPLICABLE TO**: Binarios compilados o aplicaciones móviles nativas.
- **PRIMARY USE**: Requisitos de validación técnica de seguridad.
- **OFFICIAL SOURCE**: https://owasp.org/www-project-application-security-verification-standard/
- **VERSION**: v5.0.0
- **LAST VERIFIED**: 2026-08-11
- **LIMITATIONS**: Orientado principalmente a arquitectura web.

## 6. OWASP WSTG (Web Security Testing Guide)
- **PURPOSE**: Guía de testing de seguridad de aplicaciones web.
- **SCOPE**: Metodología y pasos de test de vulnerabilidades web.
- **APPLICABLE TO**: Orientar procedimientos interactivos dinámicos web.
- **NOT APPLICABLE TO**: Código fuente estático u orquestadores cloud.
- **PRIMARY USE**: Guía técnica de testing.
- **OFFICIAL SOURCE**: https://owasp.org/www-project-web-security-testing-guide/
- **VERSION**: v4.2
- **LAST VERIFIED**: 2026-08-11
- **LIMITATIONS**: Enfocado en pruebas de caja negra/gris de red HTTP.

## 7. OWASP API Security Top 10
- **PURPOSE**: Categorización de riesgos de APIs.
- **SCOPE**: APIs REST, GraphQL, SOAP.
- **OFFICIAL SOURCE**: https://owasp.org/www-project-api-security/
- **VERSION**: 2023
- **LAST VERIFIED**: 2026-08-11

## 8. OWASP MASVS / MASTG (Mobile Application Security Verification Standard / Testing Guide)
- **PURPOSE**: Estándar y guía de pruebas para aplicaciones móviles (Android e iOS).
- **SCOPE**: Seguridad del cliente nativo móvil.
- **APPLICABLE TO**: Aplicaciones móviles y sus interacciones locales.
- **NOT APPLICABLE TO**: Aplicaciones de escritorio (Desktop) o servidores web backend.
- **OFFICIAL SOURCE**: https://mas.owasp.org
- **VERSION**: v2.1.0
- **LAST VERIFIED**: 2026-08-11

## 9. NIST SSDF (Secure Software Development Framework / SP 800-218)
- **PURPOSE**: Prácticas de desarrollo seguro.
- **SCOPE**: Ciclo de vida y cadena de suministro.
- **OFFICIAL SOURCE**: https://csrc.nist.gov/pubs/sp/800/218/final
- **VERSION**: SP 800-218 (Feb 2022)
- **LAST VERIFIED**: 2026-08-11

## 10. ISO/IEC 27001 / 27002
- **PURPOSE**: Controles y SGSI organizacional.
- **SCOPE**: Gestión corporativa de seguridad.
- **OFFICIAL SOURCE**: https://www.iso.org/standard/27001
- **VERSION**: 2022
- **LAST VERIFIED**: 2026-08-11
- **LIMITATIONS**: Un hallazgo técnico NO determina no conformidad ISO directamente (ver `rules/compliance.md`).
