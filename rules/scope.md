# Scope

Definir el alcance de la auditoría antes de cualquier trabajo.

## Alcance mínimo

- Activos/dominios/endpoints en alcance.
- Exclusa explícita (fuera de alcance).
- Modos de autorización otorgados (auditar, probar, remediar; solo los que existan).
- Niveles de actividad autorizados (L0–L4).
- Ventana de tiempo / restricciones operativas.
- Contacto autorizador y prueba de autorización.
- Reglas especiales (sitios de terceros, datos sensibles, cuentas reales).

Usar `templates/scope.md`.

## Reglas de autoridad

- La autorización para auditar **NO** autoriza explotación.
- La autorización para una prueba **NO** autoriza otras pruebas.
- La autorización L3 **NO** autoriza L4.
- La autorización para usar una credencial **NO** autoriza otras credenciales.
- La autorización para demostrar acceso **NO** autoriza extracción masiva de datos.
- La autorización para remediar un hallazgo **NO** autoriza corregir otros.
- La autorización para modificar un archivo **NO** autoriza refactorizar componentes no relacionados.

Ante cualquier expansión de alcance: **STOP → EXPLAIN → REQUEST HUMAN APPROVAL**.