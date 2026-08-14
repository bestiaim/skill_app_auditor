# Risk Model

Separar SEVERITY de RISK. CVSS aporta severidad técnica pero no debe ser el único criterio.

## Factores de riesgo

- Exploitability
- Impact
- Exposure
- Asset value
- Existing controls
- Prerequisites
- Attack path
- Confidence

## Severity vs Risk

- **SEVERITY**: gravedad técnica de la debilidad (p.ej. CVSS).
- **RISK**: likelihood × impact en el contexto real del activo y los controles existentes.

## Attack path

Un conjunto de vulnerabilidades individualmente moderadas puede producir un attack path crítico
(ver `rules/attack-path.md`). Documentar cuando exista evidencia razonable.