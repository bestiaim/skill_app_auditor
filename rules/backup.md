# Backup / Rollback Protection

Antes de cualquier cambio aprobado, determinar si corresponde crear: backup, branch, commit, snapshot,
configuration backup o database backup.

Si no existe un mecanismo razonable de rollback, advertirlo antes de modificar.
Aplicar SOLO el cambio autorizado (`rules/authorization.md`, `playbooks/remediation.md`).