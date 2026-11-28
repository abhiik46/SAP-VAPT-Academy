# Fiori / OData / CAP application security
| ID | Control | Evidence |
|---|---|---|
| API01 | Inventory | Service name, version, purpose, data classification |
| API02 | Authentication | Approved identity mechanism and test identities |
| API03 | Object access | Positive/negative role and ownership tests on synthetic records |
| API04 | Function access | Role/action matrix for reads, updates and approvals |
| API05 | Data minimization | Response schema versus approved data contract |
| API06 | Session controls | Documented timeout and logout behavior |
| API07 | CSRF | Framework-specific protection for state-changing requests |
| API08 | Input handling | Code review and approved harmless boundary tests |
| API09 | Error handling | No confidential details in user-facing errors |
| API10 | Logging | Correlation IDs and redacted event evidence |
| API11 | CAP mock identities | Confirm mock authentication is restricted to development |

Use local examples or approved test accounts and seeded records. Never enumerate unrelated real customer records. Verify response content and state, not only status codes. References: [OWASP API Security](https://owasp.org/www-project-api-security/), [CAP authorization](https://cap.cloud.sap/docs/guides/security/authorization).
