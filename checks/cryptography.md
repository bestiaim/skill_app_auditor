# Check — Cryptography

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar el uso de algoritmos criptográficos, almacenamiento y rotación de claves, generación de números pseudoaleatorios, uso de sales, vectores de inicialización (IV) y configuraciones de TLS para garantizar la confidencialidad e integridad de los datos.

## APPLICABILITY
Aplicable a cualquier software que procese datos confidenciales, implemente cifrado en reposo o tránsito, o genere firmas digitales.

## PREREQUISITES
1. Código fuente donde se realizan operaciones criptográficas.
2. Configuración de TLS del servidor e inventario de certificados.
3. Listado de algoritmos de cifrado permitidos por la política de seguridad.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de algoritmos criptográficos en el código, inspección de dependencias y pruebas de configuración TLS. MODE 2 no suele ser aplicable a menos que se requiera simulación de canal lateral con autorización.

## WHAT TO INSPECT
- Algoritmos criptográficos: Uso de algoritmos robustos (AES-GCM, RSA-OAEP, ChaCha20) y descarte de débiles (DES, 3DES, RC4, MD5).
- Claves criptográficas: Longitud de clave (AES >= 256 bits, RSA >= 3072 bits, curvas elípticas robustas) y almacenamiento seguro (HSM, KMS).
- Generación aleatoria: Uso de generadores criptográficamente seguros (p.ej., `secrets` en Python, `crypto/rand` en Go) vs no seguros (`random`, `math/rand`).
- Criptografía simétrica: Vectores de inicialización (IV) únicos y no predecibles; modos de operation seguros (GCM, CBC con relleno validado).
- Configuraciones TLS: Cifrados permitidos (TLS 1.2, 1.3), deshabilitación de suites débiles, validez de certificados.

## HOW TO INSPECT
1. **Búsqueda de Algoritmos Débiles (L1)**: Buscar palabras clave como `"DES"`, `"RC4"`, `"MD5"` en el código.
2. **Revisión de PRNG (L1)**: Verificar si las llamadas para generar tokens o ID de sesión usan librerías estándar no seguras (`random.randint`).
3. **Auditoría de Configuración TLS (L1)**: Utilizar herramientas pasivas de red o scripts de análisis de puertos para comprobar las suites de cifrado activas en el puerto HTTPS.

## SECURITY CONDITIONS
- Uso exclusivo de algoritmos recomendados internacionalmente.
- IVs generados aleatoriamente de longitud adecuada para cada cifrado.
- Generación de claves y tokens usando funciones criptográficamente seguras (`CSPRNG`).
- TLS 1.2 o 1.3 obligatorio con suites de cifrado sólidas (p.ej., ECDHE-RSA-AES128-GCM-SHA256).

## WEAKNESS INDICATORS
- Cifrado simétrico AES configurado en modo ECB (inseguro por no ocultar patrones).
- Claves criptográficas harcodeadas en strings constantes en el código.
- Uso de `MD5` o `SHA1` para firmas digitales o integridad de datos sensibles.
- Generación de contraseñas temporales utilizando la librería estándar `random`.

## FALSE POSITIVE CONSIDERATIONS
- **Uso no Criptográfico**: Uso de MD5 únicamente para generar firmas de archivos de caché rápida (sin implicaciones de seguridad).
- **Algoritmos Heredados Aislados**: Cifrado 3DES presente en el código pero únicamente activo para descifrar datos históricos archivados.

## EVIDENCE TO COLLECT
- Bloque de código donde se instancia la clase de cifrado.
- Salida de análisis de suites TLS del servidor.
- Directivas del framework para control criptográfico.

## RISK CONSIDERATIONS
- Divulgación de datos sensibles si se descifra el canal o la base de datos local.
- Spoofing de firmas si el generador pseudoaleatorio es predecible.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A02:2021-Cryptographic Failures.
- OWASP ASVS: Sección 6 (Cryptography).
- CWE: CWE-327 (Use of a Broken or Risky Cryptographic Algorithm), CWE-330 (Use of Insufficiently Random Values).

## TOOL OPTIONS
- SAST: Semgrep, Bandit.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Uso de algoritmo roto verificado en código.
- SC-09 SCOPE BOUNDARY: Auditoría que requiera acceso a infraestructura física de HSM.

## OUTPUT
- Análisis del uso de criptografía en tránsito y reposo.
- Recomendaciones de migración a algoritmos seguros.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
