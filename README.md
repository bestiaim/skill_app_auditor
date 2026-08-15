# application-security-auditor

- **Version**: `0.2.1`
- **Phase**: `Phase 5B.2.1 — Public Content Minimization Complete`
- **Status**: `Release Candidate — ready for public publication`

Skill profesional, autocontenida, modular, extensible y agnóstica del proveedor para auditar la
seguridad de aplicaciones y, exclusivamente bajo aprobación humana explícita, proponer e implementar
remediaciones o hardening.

## Qué hace

- Identifica el tipo de aplicación y su arquitectura.
- Detecta tecnologías, superficie de ataque y threat models.
- Revisa código fuente (SAST), dependencias (SCA/SBOM), secretos, configuraciones, binarios,
  aplicaciones móviles, APIs, web, contenedores, CI/CD, supply chain, criptografía, autenticación y
  autorización.
- Clasifica hallazgos con evidencia, riesgo y mapeo a frameworks.
- Produce informes y planes de remediación/hardening.
- Ejecuta pruebas activas y remediaciones **solo** bajo autorización humana granular.

## Modos de conocimiento

- WHITE BOX / GRAY BOX / BLACK BOX.

## Modos de auditoría

- **MODE 1 — NON-INTRUSIVE (L0/L1)**: análisis estático, de configuración, dependencias y plataforma.
- **MODE 2 — CONTROLLED ACTIVE (L2/L3)**: validación activa autorizada.
- **L4**: actividades de alto riesgo con aprobación independiente específica.

## Estructura

```text
SKILL.md           Orquestador principal
rules/             Principios, modos, autorización, evidencia, false positives
workflows/         Flujos por tipo de aplicación
knowledge/         Frameworks, plataformas, lenguajes, clases de vulnerabilidad
checks/            Módulos de análisis especializado
tools/             Tool Selection Engine, catálogo y estados de capacidad degradada
playbooks/         Procedimientos (passive, active, remediation, retest, safety-stop)
templates/         Plantillas de documentos
frameworks/        Referencias base de marcos
adapters/          Adaptadores por agente (no modifican la metodología)
scripts/           Utilidades de verificación de integridad del paquete
```

## Instalación y uso

Esta Skill está diseñada para utilizarse con agentes de IA que admitan
Skills, instrucciones reutilizables o carga de contexto desde archivos.

### Opción 1 — Instalar como Skill

1. Descarga o clona este repositorio.
2. Copia la carpeta `application-security-auditor` en el directorio de
   Skills utilizado por tu agente.
3. Mantén intacta la estructura interna del repositorio:

   SKILL.md
   rules/
   workflows/
   checks/
   knowledge/
   tools/
   playbooks/
   templates/
   frameworks/
   adapters/

4. Inicia una nueva sesión del agente o recarga sus Skills.
5. Solicita una auditoría indicando como mínimo:
   - aplicación o directorio objetivo;
   - tipo de auditoría deseada;
   - alcance autorizado.

El agente debe comenzar leyendo `SKILL.md`, que actúa como punto de entrada
y define la metodología, reglas de autorización y selección de workflows.

> La ubicación exacta del directorio de Skills depende del agente utilizado.
> Consulta la documentación de tu herramienta para conocer su ruta de
> instalación o mecanismo de carga de Skills.

### Opción 2 — Usar directamente desde el repositorio

Si el agente puede trabajar sobre un directorio local, no es obligatorio
instalar la Skill globalmente.

Abre o proporciona al agente este repositorio como contexto y solicita que
lea primero:

`SKILL.md`

Después indica la aplicación que deseas auditar.

Ejemplo:

"Utiliza application-security-auditor para realizar una auditoría MODE 1
white-box de la aplicación ubicada en <RUTA_APLICACION>. No modifiques la
aplicación. Genera un informe final con evidencia, clasificación, severidad
y recomendaciones."

### Flujo interno

La Skill sigue el flujo:

INPUT → SCOPE → MODE → AUTHORIZATION → CAPABILITY → WORKFLOW →
CHECKS → EVIDENCE → CLASSIFICATION → FINDING → FRAMEWORK MAPPING → REPORT

Según el tipo de aplicación, carga el workflow correspondiente desde
`workflows/` y los módulos necesarios de `checks/`, `knowledge/` y `tools/`.

Las pruebas activas, uso de credenciales, acciones L4 y modificaciones
requieren las autorizaciones definidas por la propia Skill.

## Ejemplos

- `examples/calculadora-tefim/` — informe real de auditoría (MODE 1, white-box) sobre una app híbrida
  Android (Capacitor 7), saneado para publicación. Referencia de cómo se ve un informe final completo.

## Integridad

La integridad del contenido funcional se conserva byte a byte respecto al paquete validado.
`scripts/hash_skill_baseline.py` regenera el baseline funcional canónico
(line endings LF, método `canonical-v1`); el manifiesto de archivos públicos es
`PUBLIC-FILE-MANIFEST-v0.2.1-MINIMAL.sha256`.

## Seguridad

Principio rector: **EVIDENCE FIRST**, **HUMAN-IN-THE-LOOP**, **NO SILENT REMEDIATION**,
**NO SILENT EXPLOITATION**, **MINIMUM NECESSARY PROOF**. La auditoría nunca autoriza explotación;
cada prueba, credencial, escalamiento y corrección requiere aprobación humana explícita.
Ver `SECURITY.md`.

## Licencia

MIT License. Ver `LICENSE`.
