# Lesson 5 — Fiori, SAP Gateway and OData
**Duration:** 2 hours | **Lab:** design exercise with synthetic records.

Fiori describes SAP's user experience; UI5 is a UI technology. SAP Gateway exposes supported OData services; OData is a standardized data service protocol. A browser request may pass a reverse proxy to Gateway and an ABAP backend. Frontend visibility and backend permission are separate: hiding a tile does not prove a service is protected. OData versions and service implementations differ.

## Exercise (60 min)
Design a fictional purchase-request service with employee, manager and finance roles. Employee may read own request, manager may approve assigned requests, finance may read approved requests. For each role define permitted and denied read/write/approve actions, including object-level checks. Use synthetic record IDs only. Write expected outcomes; do not infer a finding from a status code alone. A 200 may legitimately include an empty result; verify content and side effects. A 403 can arise from CSRF or another control, so isolate the intended control.

## Assessment (20 min)
Explain UI5 vs Fiori, OData vs RFC, authentication vs object authorization, why tile visibility is insufficient, and how to distinguish an access denial from a failed request. Pass 4/5. Spend 40 min on concept reading and final notes.
References: [SAP Fiori authorization](https://learning.sap.com/courses/exploring-the-authorization-concept-for-sap-fiori-on-sap-s-4hana), [OWASP API Security](https://owasp.org/www-project-api-security/).
