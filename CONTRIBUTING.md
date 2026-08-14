# Contributing

Gracias por contribuir a `application-security-auditor`. Objetivo: mantener una skill modular y
extensible sin reescribir el núcleo.

## Principios

- **EVIDENCE FIRST** y **HUMAN-IN-THE-LOOP** aplican también al contenido de la skill.
- No inventar CVE, CWE, CAPEC, ATT&CK, controles NIST/CIS/ISO/OWASP ni referencias. Si no se puede
  verificar, marcar `REFERENCE REQUIRES VERIFICATION`.
- No duplicar conocimiento; reutilizar módulos existentes.
- Mantener la separación MODE 1 / MODE 2 y la consistencia de niveles L0–L4.

## Cómo añadir contenido (sin tocar el núcleo)

- **Nuevo framework**: añade una entrada en `knowledge/frameworks/registry.md` y una nota en
  `knowledge/frameworks/` si procede.
- **Nueva clase de vulnerabilidad**: añade un archivo en `knowledge/vulnerability-classes/`.
- **Nuevo check/especialidad**: añade un archivo en `checks/` siguiendo el formato de los existentes.
- **Nuevo workflow**: añade un archivo en `workflows/`.
- **Nueva herramienta**: añade una entrada en `tools/tool-catalog.md` y en las reglas del
  `Tool Selection Engine`.
- **Nuevo adaptador de agente**: añade una carpeta en `adapters/`.

## Convenciones

- Archivos en Markdown en español, UTF-8.
- Nombre de archivo en kebab-case.
- Cada hallazgo usa el formato de `templates/finding.md`.
- Registrar versiones de referencias siempre que sea posible.

## Control de calidad

Antes de enviar un cambio, verifica:

- estructura y enlaces internos válidos;
- archivos no vacíos;
- consistencia y ausencia de duplicación importante;
- compatibilidad multiplataforma (no asumir un SO);
- alineación con MODE 1/MODE 2 y niveles L0–L4;
- human approval, minimum necessary proof y safety stop;
- framework/tool selection adecuados;
- evidence handling y portabilidad pública.

## Proceso

1. Abrir un issue o PR describiendo el cambio y qué módulo afecta.
2. Explicar por qué el cambio no requiere reescribir el núcleo.
3. Referenciar fuentes oficiales cuando introduzcas referencias de seguridad.

Gracias por mantener la skill segura, verificable y extensible.