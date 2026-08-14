# Check — Technical Privacy Controls

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar los controles técnicos aplicados a la privacidad de los datos, garantizando la protección de PII (Información de Identificación Personal), datos financieros y médicos, implementando cifrado en tránsito y reposo, minimización de datos y mecanismos de retención y borrado.

## APPLICABILITY
Cualquier aplicación que procese, almacene o transmita datos personales de usuarios finales.

## PREREQUISITES
1. Inventario de datos que identifique categorías de PII procesadas.
2. Código fuente de la base de datos, capas de modelo y llamadas externas de red.
3. Configuración de retención de datos en la base de datos de producción.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de almacenamiento, flujos de datos en código e inspección de integraciones de terceros. MODE 2 no suele ser aplicable para privacidad a menos que se requiera validar procesos de purga automatizada.

## WHAT TO INSPECT
- Almacenamiento de PII: Cifrado de datos personales en bases de datos (reposo).
- Transmisión de PII: Uso obligatorio de protocolos cifrados (TLS) para todo envío de datos personales a clientes o APIs de terceros.
- Minimización de datos: Comprobar que solo se recopilen y almacenen los campos de datos indispensables para la lógica del negocio.
- Terceros: APIs de análisis, analíticas web o marketing que reciban datos personales sin consentimiento o sin enmascarar.
- Procesos de borrado: Implementación de la funcionalidad de eliminación completa de la cuenta de usuario (derecho al olvido).

## HOW TO INSPECT
1. **Mapeo de Flujos de PII (L1)**: Buscar variables de bases de datos que contengan campos como `email`, `phone`, `address`, `ssn` y trazar su almacenamiento.
2. **Revisión de Librerías de Terceros (L1)**: Comprobar si se inyectan scripts de rastreo (p.ej., Google Analytics, Facebook Pixel) enviando IDs de usuario o datos de formularios.
3. **Auditoría de Borrado (L1)**: Verificar si las queries de eliminación ejecutan un borrado físico de los datos o si los registros permanecen activos indefinidamente marcados como "deshabilitados".

## SECURITY CONDITIONS
- Los datos PII sensibles se almacenan cifrados en base de datos mediante algoritmos fuertes (p.ej., AES-256-GCM).
- Transmisión exclusiva de PII sobre HTTPS/TLS.
- Enmascaramiento aplicado a la PII en interfaces de usuario administrativas (p.ej. `us***@email.com`).
- Procesos automáticos de retención que purguen datos tras cumplirse el plazo legal definido.

## WEAKNESS INDICATORS
- Almacenamiento de correos electrónicos, nombres y teléfonos en base de datos en texto plano y sin controles de acceso.
- Transmisión de parámetros de identificación de usuarios en la query string de la URL (fuga en cabecera Referer).
- Envío de datos PII en peticiones GET de telemetría a servidores de terceros.

## FALSE POSITIVE CONSIDERATIONS
- **Uso Operativo Indispensable**: Almacenamiento temporal en caché en memoria de datos de sesión necesarios para el flujo inmediato de la transacción del usuario.

## EVIDENCE TO COLLECT
- Fragmento de esquema de base de datos o modelo de datos afectado.
- Capturas de trazas de red que muestren el envío de PII.
- Código fuente de la lógica de enmascaramiento de datos.

## RISK CONSIDERATIONS
- Fuga de datos de clientes que resulte en sanciones legales severas (GDPR, CCPA) y daño de reputación de la empresa.
- Exposición de datos personales a través de interceptores o logs del sistema.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A04:2021-Insecure Design.
- OWASP ASVS: Sección 8 (Data Protection).
- CWE: CWE-359 (Exposure of Private Personal Information to an Unauthorized Actor).

## TOOL OPTIONS
- SAST: Semgrep, Bandit.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Almacenamiento de PII en texto plano verificado en el esquema de base de datos o código fuente.
- SC-06 DATA EXPOSURE BEYOND NEED: Redactar los registros de PII en el reporte final para proteger los datos reales de los usuarios.

## OUTPUT
- Evaluación técnica de controles de privacidad y protección de PII.
- Hallazgos detallados de privacidad según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
