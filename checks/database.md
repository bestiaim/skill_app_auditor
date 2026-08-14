# Check — Database Security

> Ref: checks/CHECK-CONTRACT.md
> SPECIALIZED PROCEDURE STATUS: COMPLETE

## PURPOSE
Evaluar los controles de seguridad en las bases de datos de la aplicación, incluyendo privilegios de cuentas de servicio, cifrado de datos en reposo y tránsito, prevención de inyecciones SQL y configuraciones de red.

## APPLICABILITY
Aplicable a cualquier aplicación que utilice sistemas de almacenamiento de datos relacionales (RDBMS) o NoSQL.

## PREREQUISITES
1. Código de migración y definición de esquemas.
2. Archivos de configuración de conexión a bases de datos (`datasource`).
3. Credenciales de la cuenta de base de datos de la aplicación en el entorno de desarrollo.

## DEFAULT MODE
MODE 1 (L0/L1) para análisis de código, esquemas de bases de datos y configuraciones. MODE 2 (L2/L3) para validar permisos y controles de acceso activos ejecutando consultas directas (con autorización).

## WHAT TO INSPECT
- Prevención de inyecciones SQL: prepared statements, parametrización y uso seguro de ORM.
- Privilegios de la cuenta de conexión (mínimo privilegio, evitar uso de root/sa/superuser).
- Cifrado en tránsito: TLS obligatorio en las conexiones cliente-servidor.
- Cifrado en reposo: Datos confidenciales cifrados a nivel de columna (PII, tarjetas) o de almacenamiento.
- Seguridad a nivel de fila (Row-Level Security) en bases de datos multi-tenant.
- Gestión de copias de seguridad: Cifrado y permisos de acceso a backups.

## HOW TO INSPECT
1. **Revisión de SQL Dinámico (L1)**: Buscar en el código concatenaciones en queries SQL crudas en lugar de placeholders (`?`).
2. **Auditoría de Cuentas de Servicio (L1)**: Validar la configuración del connection string para comprobar si el usuario de la app posee privilegios de administración (como DDL/drop table).
3. **Validación de Parámetros TLS (L1)**: Confirmar en las propiedades de la conexión (JDBC/ODBC) que se exija SSL/TLS (p.ej., `sslmode=require`).

## SECURITY CONDITIONS
- Todas las consultas SQL que utilicen datos variables están parametrizadas.
- La cuenta de base de datos de la aplicación solo posee permisos DML (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) en las tablas estrictamente necesarias.
- Cifrado TLS enforced para todo el tráfico de la base de datos.
- Datos altamente sensibles (como contraseñas o tokens de recuperación) hasheados o cifrados antes de ingresar a la base de datos.

## WEAKNESS INDICATORS
- Consultas SQL creadas concatenando inputs del usuario.
- Aplicación conectada usando privilegios de superusuario (`root`, `postgres`, `sa`).
- Configuración de conexión de base de datos con SSL deshabilitado (`sslmode=disable`).
- Almacenamiento de contraseñas de usuarios de la aplicación en texto plano.

## FALSE POSITIVE CONSIDERATIONS
- **Queries Estáticas dinámicas**: Concatenaciones en código de cadenas SQL que no incorporan variables externas, sino constantes internas definidas en tiempo de compilación.
- **Privilegios DDL Justificados**: Procesos automatizados de migración que justificadamente requieren crear o alterar tablas durante el despliegue de una nueva versión.

## EVIDENCE TO COLLECT
- Fragmento de código de la consulta SQL vulnerable.
- Propiedades de configuración del connection string.
- Volcado del esquema de la base de datos que evidencie el tipo de dato de las contraseñas.

## RISK CONSIDERATIONS
- Compromiso total de la confidencialidad, integridad y disponibilidad de la información empresarial (extracción total de base de datos).
- Ejecución remota de comandos en el servidor de base de datos.

## FRAMEWORK MAPPING GUIDANCE
- OWASP Top 10: A03:2021-Injection.
- OWASP ASVS: Sección 5 (Validation, Sanitization and Encoding), Sección 10 (Malicious Code).
- CWE: CWE-89 (Improper Neutralization of Special Elements used in an SQL Command).
- CAPEC: CAPEC-66 (SQL Injection).

## TOOL OPTIONS
- SAST: Semgrep, Bandit, CodeQL.

## STOP CONDITIONS
- SC-01 EVIDENCE SUFFICIENT: Inyección SQL demostrada en código mediante análisis estático.
- SC-02 UNEXPECTED STATE CHANGE: Modificación inadvertida de registros de base de datos.
- SC-05 DATA MODIFICATION: Detener la actividad inmediatamente si se inicia cualquier alteración de registros.

## OUTPUT
- Inventario de conexiones y privilegios de bases de datos.
- Vulnerabilidades reportadas según `templates/finding.md`.

## OPERATIONAL STATUS
OPERATIONAL

## SPECIALIZED PROCEDURE STATUS
COMPLETE
