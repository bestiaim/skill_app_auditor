# Platform Knowledge

Resumen por plataforma para orientar el análisis. Cargar los checks pertinentes según plataforma.

## Web
HTML/CSP, HTTP headers, cookies, CORS, TLS, server config, framework config, cache.

## Windows
PE metadata, imports/exports, digital signature, certificate, manifest, requested privileges,
DLL loading, compiler protections.

## Linux/ELF
Header, symbols, sections, RPATH/RUNPATH, PIE, NX, RELRO, canaries, FORTIFY, SUID/SGID, capabilities.

## macOS
Mach-O, entitlements, signing, notarization, sandbox, Keychain.

## Android
Manifest, permissions, exported components, WebView, network security config, cleartext, storage,
SharedPreferences, SQLite, backups, debug.

## iOS
Info.plist, entitlements, ATS, Keychain, URL schemes, storage, clipboard, screenshots.

## Container
Base image, root execution, capabilities, privileged, secrets, mounts, volumes, ports, networks,
read-only FS, resource limits, Docker socket, multi-stage builds.

## Dinámico
Consultar `playbooks/controlled-active-validation.md` y `knowledge/vulnerability-classes/`.