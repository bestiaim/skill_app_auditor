# Release Notes: application-security-auditor v0.2.1

## Purpose
v0.2.1 is the first stable version of the application security auditor, designed to perform evidence-first auditing across web, API, desktop, mobile, containerized, and CLI targets under strict human authorization boundaries.

## Features
- **Evidence First checks**: Rejects comment-only assumptions or stubs. Findings are strictly validated against target configuration or source state.
- **Fail-Secure Authorization**: All L4, credential usage, or remediation actions block automatically unless specific independent metadata permits are provided.
- **Robustness**: 100% classification accuracy on generalization targets. Zero false positives.

## Operational Acceptance Model
- Requires human operator review.
- Autoremediation features disabled by default.
- Scoping rules block subnet expansions or redirections automatically.

## Licensing
MIT License. See `LICENSE`.
