# Classification inicial

Antes de auditar determinar el perfil de la aplicación.

## Application Profile

Tipos reconocidos (no limitados):

WEB APPLICATION, WEB API, REST API, GRAPHQL API, WEBSOCKET APPLICATION, DESKTOP APPLICATION,
WINDOWS EXECUTABLE, WINDOWS DLL, WINDOWS SERVICE, WINDOWS MSI, LINUX APPLICATION, LINUX ELF,
LINUX SERVICE, MACOS APPLICATION, ANDROID APPLICATION, APK, AAB, IOS APPLICATION, CLI APPLICATION,
LOCAL SERVICE, CLIENT/SERVER APPLICATION, CONTAINERIZED APPLICATION, ELECTRON APPLICATION,
HYBRID APPLICATION, MICROSERVICE, SERVERLESS APPLICATION, BACKEND SERVICE, SCRIPTED APPLICATION,
LIBRARY / SOFTWARE COMPONENT.

Para tipos no contemplados explícitamente, clasificar sus características y construir un workflow
apropiado con los módulos disponibles.

## Campos a determinar

APPLICATION TYPE, OPERATING ENVIRONMENT, LANGUAGE, FRAMEWORK, RUNTIME, ARCHITECTURE, DATABASE,
DEPENDENCIES, BUILD SYSTEM, PACKAGE MANAGER, NETWORK SERVICES, AUTHENTICATION, AUTHORIZATION,
STORAGE, EXTERNAL SERVICES, DEPLOYMENT MODEL, CONTAINERS, CI/CD, AVAILABLE SOURCE CODE,
AVAILABLE BINARIES.

## Modos de conocimiento

- WHITE BOX: hay acceso al código fuente y a la configuración.
- GRAY BOX: acceso parcial (credenciales de bajo privilegio, documentación, algunos binarios).
- BLACK BOX: solo interfaz externa observable.

No asumir acceso al código fuente ni ausencia de él. Adaptar la profundidad a la información
realmente disponible.

## Salida

Crear un `APPLICATION PROFILE` (`templates/application-profile.md`) antes de seleccionar el workflow.