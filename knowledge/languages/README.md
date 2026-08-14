# Language Knowledge — Specialized Analysis

Guía especializada para el análisis de código estático (SAST) adaptada a cada lenguaje y sus primitivas sensibles.

## 1. Metodología de Trazado
Para cualquier lenguaje, rastrear flujos de la siguiente forma:
`ENTRY POINT (Source) -> DATA FLOW -> TRANSFORMATION -> VALIDATION -> SINK (Sumidero vulnerable)`

## 2. Niveles de Confianza de Hallazgos
- **CONFIRMED**: Flujo completo de datos verificado desde el source hasta el sink sin ninguna mitigación intermedia.
- **HIGH CONFIDENCE**: Sink vulnerable identificado con flujo de datos controlable, pero se asume comportamiento del runtime.
- **PROBABLE**: El patrón de código es sospechoso pero la alcanzabilidad no está totalmente demostrada.
- **POTENTIAL**: Coincidencia textual (grep) de una función sospechosa sin trazado de flujo completo.

---

## 3. Primitivas y Especificaciones por Lenguaje

### Python
- **Common Frameworks**: Django, Flask, FastAPI, Tornado.
- **Dependency Manifests**: `requirements.txt`, `Pipfile`, `pyproject.toml`.
- **Sinks Inseguros**: `eval()`, `exec()`, `os.system()`, `subprocess.Popen(shell=True)`.
- **Crypto & Secrets**: Librerías obsoletas como `pycrypto`. Usar `cryptography` o `secrets`.
- **Deserialización**: `pickle.loads()`, `yaml.load()` (sin `SafeLoader`).

### JavaScript / TypeScript
- **Common Frameworks**: Express, NestJS, React, Angular, Vue.
- **Dependency Manifests**: `package.json`, `package-lock.json`, `yarn.lock`.
- **Sinks Inseguros**: `eval()`, `setTimeout(string)`, `child_process.exec()`, `innerHTML` (en SPA).
- **Deserialización**: `JSON.parse` (riesgo de Prototype Pollution si no se valida).

### Java / Kotlin
- **Common Frameworks**: Spring Boot, Quarkus, Android SDK.
- **Dependency Manifests**: `pom.xml`, `build.gradle`, `build.gradle.kts`.
- **Sinks Inseguros**: `Runtime.getRuntime().exec()`, `ProcessBuilder`, SQL concatenado con `Statement`.
- **Deserialización**: `ObjectInputStream.readObject()`, vulnerabilidades XML (XXE en `DocumentBuilderFactory`).

### C / C++
- **Sinks Inseguros**: `strcpy()`, `strcat()`, `sprintf()`, `gets()`, `system()`.
- **Mitigaciones**: Exigir `-fstack-protector-all`, `-D_FORTIFY_SOURCE=2`, ASLR/DEP del linker.

### Go
- **Sinks Inseguros**: `os/exec.Command` con argumentos crudos, queries SQL usando `db.Query(fmt.Sprintf(...))`.
- **Criptografía**: Evitar `crypto/md5`, `crypto/sha1`. Usar CSPRNG (`crypto/rand`).

### Rust
- **Sinks Inseguros**: Bloques `unsafe { ... }` mal validados, `std::process::Command` ejecutando shells.
- **Dependency Manifests**: `Cargo.toml`, `Cargo.lock`.

### C# / .NET
- **Sinks Inseguros**: `Process.Start()`, queries SQL dinámicas en Entity Framework (`FromSqlRaw` con concatenación).
- **Deserialización**: `BinaryFormatter.Deserialize()`, `JsonConvert.DeserializeObject` con tipos dinámicos.

### PHP
- **Sinks Inseguros**: `eval()`, `system()`, `exec()`, `passthru()`, `unserialize()`.

### Ruby
- **Sinks Inseguros**: `eval()`, `Kernel.system()`, `` (backticks), `Marshal.load()`.

### Shell / PowerShell
- **Sinks Inseguros**: Ejecución de scripts descargados (`curl | sh`, `Invoke-Expression (IEX)`).