# Lesson 17 — OData and API authorization
**Time:** 2 hours | **Lab:** synthetic local policy tests.

## Theory (40 min)
OData exposes structured data and operations over HTTP. Service metadata describes capabilities but is not proof of permissions. Object-level authorization restricts access to individual records; function-level authorization restricts actions. In SAP landscapes, frontend visibility, Gateway service access and backend business authorization may differ. CSRF protection addresses unwanted state-changing browser requests; it does not grant business permissions.

## Exercise (55 min)
Run [local authorization lab](../labs/01-authorization-model/README.md). Translate its cases to an imagined purchase-order API with approved seeded records. Define reader/manager/auditor actions and record ownership. Include allowed reads, denied cross-organization reads, denied self-approval and authorized approval. Record expected response content, state and audit evidence. In genuine SAP use only preapproved test identities, seeded records and scoped actions. Distinguish an authentication failure from an authorization or CSRF failure before reporting.

## Assessment (20 min)
Explain object-level vs function-level authorization, service metadata vs access, CSRF vs authorization, why a 200 can be misleading, and how to prove no state change. Pass 4/5. Notes 5 min.
References: [OWASP API Security](https://api-security.owasp.org/), [CAP users and roles](https://cap.cloud.sap/docs/guides/security/cap-users), [SAP Fiori authorization](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-fiori-on-sap-s-4hana).
