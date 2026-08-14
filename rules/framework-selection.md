# Framework Selection Engine

El motor de selección de frameworks asegura que cada mapeo sea contextual, preciso y defendible bajo el principio:
`TECHNICAL EVIDENCE -> WEAKNESS -> VULNERABILITY -> ATTACK SCENARIO -> IMPACT -> RISK -> FRAMEWORK MAPPING`

## Pipeline de Decisión
```
OBSERVACIÓN TÉCNICA
  ↓ (¿Cuál es la debilidad de código?)
CWE (Weakness Primary)
  ↓ (¿Afecta a un producto/versión conocida?)
CVE (Vulnerability Instance)
  ↓ (¿Cómo se explota en la práctica?)
CAPEC (Attack Pattern)
  ↓ (¿Qué técnica táctica permite ganar?)
ATT&CK (Adversary Context)
  ↓ (¿A qué superficie pertenece la app?)
OWASP Project (Web/API/Mobile)
  ↓ (¿Qué control defensivo lo mitiga?)
NIST/CIS/ISO (Control Context)
```

## Preguntas Clave
- **¿Qué debilidad existe?** (Mapear CWE correspondiente).
- **¿Existe un CVE publicado aplicable?** (Solo si aplica a componente + versión + configuración).
- **¿El CAPEC seleccionado describe directamente la inyección/explotación?**
- **¿El ATT&CK describe comportamiento post-explotación plausible?** (Si no, marcar `NOT APPLICABLE`).
- **¿Qué sección de ASVS/MASVS cubre este requisito técnico?** (No inventar secciones ni mezclar ASVS en escritorio).
- **¿Es un fallo organizativo o técnico?** (No atribuir fallos de "Incumplimiento de ISO 27001" sin auditoría corporativa).
