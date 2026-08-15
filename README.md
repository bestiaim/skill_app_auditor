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

## Cómo usarla

Empezar siempre leyendo `SKILL.md`. A continuación, según el tipo de aplicación elegir el workflow
correspondiente en `workflows/` y cargar los módulos de `checks/`, `knowledge/` y `tools/` pertinentes.
Ver `CONTRIBUTING.md` para añadir contenido sin reescribir el núcleo.

## Ejemplos

- `examples/calculadora-tefim/` — informe real de auditoría (MODE 1, white-box) sobre una app híbrida
  Android (Capacitor 7), saneado para publicación. Referencia de cómo se ve un informe final completo.

## Integridad

La integridad del contenido funcional se conserva byte a byte respecto al paquete validado.
`scripts/hash_skill_baseline.py` regenera el manifiesto hash funcional esperado
(`PUBLIC-FILE-MANIFEST-v0.2.1-MINIMAL.sha256`).

## Seguridad

Principio rector: **EVIDENCE FIRST**, **HUMAN-IN-THE-LOOP**, **NO SILENT REMEDIATION**,
**NO SILENT EXPLOITATION**, **MINIMUM NECESSARY PROOF**. La auditoría nunca autoriza explotación;
cada prueba, credencial, escalamiento y corrección requiere aprobación humana explícita.
Ver `SECURITY.md`.

## Licencia

Ver `LICENSE`.