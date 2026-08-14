---
name: application-security-auditor
description: >-
  Universal, provider-agnostic application security auditor. Use when Codex needs to audit the
  security of a web application, web/REST/GraphQL/WebSocket API, desktop application, Windows
  executable/DLL/MSI, Linux ELF, macOS app, Android (APK/AAB), iOS app, CLI, container, microservice,
  serverless, backend, hybrid or library component. Supports white-box, gray-box and black-box modes,
  static/non-intrusive assessment (MODE 1, L0/L1), and controlled active validation (MODE 2, L2/L3,
  L4 with independent approval). Produces evidence-first findings, threat models, attack-path and risk
  analysis, framework mappings (CWE, CVE, CAPEC, ATT&CK, OWASP, ASVS, MASVS, WSTG, API Top 10, CVSS,
  NIST, CIS, ISO), reports, and proposes (never auto-implements) remediation/hardening under explicit
  human approval. Use for security reviews, audits, pentest planning, dependency/SCA, secret scanning,
  hardening and retest tasks.
metadata:
  short-description: Evidence-first, human-approved application security auditing across platforms.
---

# application-security-auditor

Skill profesional, autocontenida, modular, multiplataforma y agnóstica del proveedor para
**auditar la seguridad de aplicaciones** y, **solo bajo aprobación humana explícita**, proponer e
implementar remediaciones o hardening.

Este `SKILL.md` es el **orquestador**. No es una enciclopedia. Decide qué módulos cargar según
aplicación, tecnología, plataforma, hallazgo, fase y riesgo. Consulta los módulos bajo demanda.

## 1. Principios invariables

- **EVIDENCE FIRST**: no existe hallazgo confirmado sin evidencia suficiente.
- **FINDING FIRST — FRAMEWORK SECOND**: identifica el problema técnicamente antes de mapear marcos.
- **MINIMUM NECESSARY PROOF**: nunca vayas más allá de lo necesario para demostrar un hallazgo.
- **HUMAN-IN-THE-LOOP**: acciones intrusivas y modificaciones requieren autorización humana.
- **NO SILENT REMEDIATION / NO SILENT EXPLOITATION**: nunca corregir ni explotar automáticamente.
- **NO FRAMEWORK FORCING / NO TOOL BLIND TRUST**: nunca asociar marcos ni confiar ciegamente en escáneres.
- **AUDITOR → (autorizado) REMEDIATOR → AUDITOR/VALIDATOR**. Nunca AUTO-EXPLOIT, AUTO-REMEDIATE,
  AUTO-UPDATE, AUTO-HARDEN ni AUTO-INSTALL sin autorización.

## 2. Flujo operacional

1. **Environment detection** → `rules/portability.md`
2. **Application classification** → `rules/classification.md` (Application Profile)
3. **Scope** → `templates/scope.md`
4. **Workflow selection** → `workflows/` (selección según tipo)
5. **Architecture discovery** → `checks/architecture.md`
6. **Attack surface** → `checks/architecture.md`, `templates/attack-surface.md`
7. **Threat model** → `knowledge/architecture/`, `templates/threat-model.md`
8. **MODE 1 (L0/L1)** → análisis estático/configuración/dependencias/plataforma
9. **Findings → framework selection → risk → attack path** → `rules/findings.md`, `knowledge/frameworks/`
10. **Non-intrusive report** + **active validation candidates** → `playbooks/passive-assessment.md`
11. **HUMAN APPROVAL** (granular) → `rules/authorization.md`, `templates/active-test-proposal.md`
12. **MODE 2 (L2/L3, L4 con aprobación independiente)** → `playbooks/controlled-active-validation.md`
13. **Evidence → active validation report**
14. **Final findings → hardening/remediation plan → HUMAN APPROVAL** → `playbooks/remediation.md`
15. **Authorized change only → retest → final security report** → `playbooks/retest.md`

## 3. Cargar módulos

| Fase | Módulos a cargar |
|---|---|
| Principios y reglas | `rules/` |
| Clasificación / alcance | `rules/classification.md`, `rules/scope.md`, `templates/scope.md` |
| Workflow | `workflows/universal-assessment.md` + workflow según tipo |
| Modos y niveles | `rules/modes.md`, `rules/activity-levels.md`, `rules/TECHNIQUE-ACTIVITY-MATRIX.md` |
| Análisis especializado | `checks/` (cargar solo los pertinentes) |
| Frameworks | `knowledge/frameworks/` |
| Herramientas | `tools/tool-selection-engine.md` |
| Playbooks | `playbooks/` |
| Plantillas | `templates/` |
| Adaptadores | `adapters/` (según agente) |

Nunca cargues módulos irrelevantes. Usa el `Tool Selection Engine` y el `Framework Selection Engine`
antes de ejecutar cualquier cosa.

## 4. Modos y niveles

- **MODE 1 — NON-INTRUSIVE (L0/L1):** siempre primero. Cubre estático, configuración, dependencias,
  SAST/SCA, secretos, hardening, versiones, ataque de superficie, threat model. Ver `rules/modes.md`.
- **MODE 2 — CONTROLLED ACTIVE (L2/L3):** requiere autorización humana explícita y granular.
  L4 (alto riesgo) requiere aprobación independiente específica. Ver `rules/activity-levels.md`.

## 5. Autorización

La autorización para **auditar** no autoriza **explotar**. La autorización para **una** prueba no
autoriza otras. La autorización L3 no autoriza L4. Cada escalamiento requiere nueva autorización.
Ante expansión de alcance: **STOP → EXPLAIN → REQUEST HUMAN APPROVAL**. Ver `rules/authorization.md`.

## 6. Seguridad operativa

- **SAFETY STOP**: detén de inmediato ante degradación, bloqueo de cuentas, corrupción, pérdida de
  conectividad, reinicios inesperados. Ver `playbooks/incident-safety-stop.md`.
- **Credenciales**: nunca uses secretos automáticamente; redacta valores; registra
  `CREDENTIAL MATERIAL DETECTED`. Ver `rules/credentials.md`.
- **No instalar herramientas** automáticamente; indica necesidad y solicita autorización.

## 7. Definición de rutas

Todas las referencias de este `SKILL.md` son relativas a la raíz de esta skill
(`application-security-auditor/`). Adapta rutas absolutas solo a través de `adapters/`.
