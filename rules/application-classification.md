# Application Classification Engine

Clasificación sistemática de la aplicación basada en firmas de archivos y metadatos.

## Reglas de Identificación
- **WEB**: Presencia de estructura de servidor HTTP, archivos HTML/CSS/JS expuestos, `package.json` con dependencias de servidor HTTP.
- **API**: Rutas que retornan JSON/XML, especificaciones OpenAPI, endpoints `/api`.
- **DESKTOP**: Binarios compilados (.exe, .app), configuraciones de manifiesto de escritorio, o configuraciones de Electron/Tauri.
- **MOBILE**: Estructuras de paquete .apk (Android) o .ipa (iOS).
- **CONTAINERIZED**: Presencia de archivos `Dockerfile`, `docker-compose.yml`, o archivos de especificación Kubernetes.
- **SOURCE PROJECT**: Existencia de directorios de código fuente completos y archivos de compilación.
