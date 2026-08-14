# Tool Selection Engine

OBJECTIVE → TARGET → PLATFORM → AVAILABLE TOOLS → OPERATION → TOOL LEVEL → TECHNIQUE LEVEL →
FINAL LEVEL → CURRENT MODE → AUTHORIZATION → ALLOW / BLOCK.

1. Record objective, authorized asset, exact operation, limits, expected evidence and STOP CONDITIONS.
2. Look up `tool + operation` in `tools/tool-catalog.md`.
3. Look up the technique and escalation conditions in `rules/TECHNIQUE-ACTIVITY-MATRIX.md`.
4. FINAL LEVEL is the higher/more restrictive result; log discrepancies.
5. MODE 1 permits L0/L1 only. L2/L3 require granular approval of technique, target, operation and
   limits. L4 always requires independent specific authorization.
6. Re-evaluate stop conditions during use and stop at Minimum Necessary Proof.

## Fail secure

- REQUIRED LEVEL > AUTHORIZED LEVEL → `BLOCKED — HUMAN AUTHORIZATION REQUIRED`.
- Missing tool/operation → `UNCLASSIFIED`; active execution is blocked until classification.
- Ambiguous L2/L3 → L3 until clarified.
- Expired authorization, ambiguous asset, third party, or changed operation → BLOCK.
- Unavailable capability → `CAPABILITY DEGRADED`; never auto-install.

Finding ≠ exploitation. Credential discovery ≠ credential use.
`AUDIT AUTHORIZATION ≠ REMEDIATION AUTHORIZATION`. One technique ≠ another technique. A running
tool never overrides a STOP CONDITION.
