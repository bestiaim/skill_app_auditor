# Check — Supply Chain Security

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar los riesgos de la cadena de suministro de software, incluyendo ataques de confusión de dependencias, typosquatting, integridad de los paquetes fuentes, scripts de instalación automática y procedencia del software.

## APPLICABILITY
Proyectos que consumen paquetes de repositorios públicos (npm, PyPI, Maven Central) y automatizan procesos de integración y despliegue.

## PREREQUISITES
1. Lista de dependencias del proyecto y configuración de registros de paquetes.
2. Acceso a las configuraciones de CI/CD del proyecto.
3. Herramientas de análisis de integridad y procedencia.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de manifiestos, firmas y orígenes de paquetes. MODE 2 (L2/L3) para validar firmas y comportamientos de descarga de artefactos durante compilaciones aisladas con autorización previa.

## WHAT TO INSPECT
- Nombres de dependencias (para evitar Typosquatting o nombres similares a librerías populares).
- Confusión de dependencias: Configuración de repositorios internos/privados vs públicos.
- Scripts de pre-instalación o post-instalación de paquetes (`preinstall` en npm).
- Firmas digitales y hashes de integridad de los paquetes descargados.
- Uso de componentes de terceros firmados y procedencia verificada (SLSA).
- Acciones de terceros utilizadas en workflows de compilación sin hash fijo de commit.

## HOW TO INSPECT
1. **Auditoría de Orígenes (L1)**: Verificar si la app descarga paquetes privados desde registros públicos, lo que facilita Dependency Confusion.
2. **Revisión de Scripts de Instalación (L1)**: Buscar directivas de scripts de ciclo de vida en dependencias que ejecuten comandos shell arbitrarios al instalar.
3. **Fijación de Commits (L1)**: Comprobar que en los workflows de CI/CD las acciones de terceros usen hashes SHA de commit estáticos en lugar de tags mutables (`v1.2.3`).

## SECURITY CONDITIONS
- Registros de paquetes configurados para evitar la resolución de paquetes privados en repositorios públicos.
- Descarga de dependencias protegida mediante hashes de integridad estrictos.
- Scripts de instalación de dependencias desactivados si no son indispensables (`ignore-scripts`).
- Acciones e imágenes de CI/CD referenciadas mediante hash SHA-256 inmutable.

## WEAKNESS INDICATORS
- Paquetes en el manifiesto con nombres sospechosamente parecidos a librerías conocidas (p.ej. `reqeusts` en lugar de `requests`).
- Workflows de compilación que ejecutan `curl | sh` sin validar la integridad del script.
- Uso de paquetes que carecen de procedencia verificada u orígenes de confianza.

## FALSE POSITIVE CONSIDERATIONS
- **Scripts Internos Seguros**: Scripts de ciclo de vida configurados internamente por el equipo de desarrollo para enlazar componentes nativos (p.ej. compilar C++ nativo local).

## EVIDENCE TO COLLECT
- Configuración de resolución de paquetes (.npmrc, pip.conf).
- Workflows de CI/CD con llamadas a actions no ancladas.
- Lista de dependencias sospechosas de typosquatting.

## RISK CONSIDERATIONS
- Compromiso del entorno de desarrollo o compilación (RCE en el runner de CI/CD).
- Inyección de código malicioso silencioso en los artefactos de producción.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A06:2021-Vulnerable and Outdated Components, A08:2021-Software and Data Integrity Failures.
- CWE: CWE-353 (Missing Support for Integrity Check).

## TOOL OPTIONS
- Analizadores de CI/CD: `scorecard` (OpenSSF), `actionlint`.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Fuga de resolución de nombres privados a registros públicos demostrada en configuración.
- SC-02 UNEXPECTED STATE CHANGE: Scripts de preinstalación modificando variables de entorno del sistema de desarrollo.

## OUTPUT
- Evaluación de riesgos de cadena de suministro.
- Hallazgos detallados de integridad según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
