# AccountOps security summary

| Check | Observed result |
|---|---|
| Offline defensive source check | 30 source files examined, with zero matches for the scoped rules covering selected unsafe execution, unsafe deserialization and recognizable credential patterns. |
| Input and protocol tests | Reject malformed and duplicate account data, oversized or untyped write bodies, cross-origin writes and invalid Activity write credentials. Test responses include content and frame policy headers. |
| Persistence and configuration | ORM binding handles input values. A unique index enforces email rules. Private settings are generated at runtime. The API and Compose monitoring bindings are configured for loopback. |
| Bandit | Tool unavailable in this environment. No Bandit output. |
| pip-audit | Tool and advisory access unavailable. Dependency vulnerability status remains unassessed. |
| Trivy | Tool and Docker image unavailable. Image vulnerability status remains unassessed. |

The recorded Red test found duplicate update side effects on normalized request retries. The fix compares validated values to stored values and skips timestamp and audit changes when the representation is identical. The passing test verifies one update activity. Application responses and audit logs exclude credentials, and request logs exclude customer payloads. JSON body checks depend on validated transport framing in the supported HTTP server.

The independent local demo has no end-user identity, RBAC, TLS termination or rate limit. Keep the system on loopback with synthetic records. The Activity write key protects the internal write route. Configuration scopes and locally verified checks do not establish the absence of vulnerabilities.
