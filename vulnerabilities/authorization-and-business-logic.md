# Broken authorization and business logic in SAP

**Scope:** a vulnerability class, not a claim that every SAP system is affected. Reviewed 2026-11-28. Prerequisites: [roles](../lessons/08-roles-and-authorization.md), [OData](../lessons/17-odata-api-security.md).

## Architecture and root cause
```mermaid
flowchart LR
 U[Authenticated user] --> F[Fiori or other client]
 F --> S[Backend service]
 S --> C{Role, object, organization, workflow checks}
 C -->|Allowed| D[Business operation]
 C -->|Denied| N[No state change]
```
A valid identity or visible menu does not establish permission to every record or operation. Missing or incorrectly scoped backend checks can expose data or allow unauthorized changes. Separation of duties adds business constraints such as independent approval. A role conflict is not automatically a confirmed unauthorized operation.

## Assessment design
| Control | Expected | Evidence |
|---|---|---|
| Authentication | Anonymous access denied | Approved account test |
| Function access | Only assigned approver may approve | Seeded action test |
| Object access | Buyer sees only entitled records | Two seeded records with distinct owners |
| Organization | Access limited to assigned scope | Role matrix and seeded records |
| Workflow | No self-approval or repeat approval | Before/after synthetic state |
| Audit | Expected events recorded | Redacted logs, if configured |

Use only approved test accounts and seeded data. Verify the backend result, state and positive control; a status code alone is insufficient. See [local Python lab](../labs/01-authorization-model/README.md) and [fictional evidence](../assessments/final-capstone/evidence.md). The local model is not real SAP runtime validation.

## Remediation and detection
Enforce authorization at the service and business-operation layers, apply least privilege, review combined roles and add regression tests. Monitor approved authorization and business event sources; assess unexplained activity with business owners rather than assume every denial is malicious.

## Interview checkpoint
Why does hiding a Fiori tile not prove that an OData operation is secured? How do you distinguish object authorization, function authorization and segregation of duties?

Sources: [SAP ABAP authorization documentation](https://help.sap.com/docs/abap-cloud/abap-keywords-standard-abap/abap-authorizations), [OWASP API Security](https://owasp.org/www-project-api-security/).
