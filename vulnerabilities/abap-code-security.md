# ABAP secure code review: recurring vulnerability classes

**Reviewed:** 2026-11-28. This is a conceptual guide, not an allegation about a specific SAP release.

| Class | Root cause | Defensive review | Correction |
|---|---|---|---|
| Missing authorization | Business operation lacks correct permission check | Trace access checks and result handling | Enforce appropriate backend permissions |
| Unsafe query construction | Untrusted input influences dynamic query structure | Review data flow and query APIs | Prefer static or appropriately bound queries |
| Unsafe output | Untrusted content rendered in an incompatible context | Review rendering and encoding | Context-appropriate escaping |
| Excess data disclosure | Service returns data beyond its approved contract | Compare response schema with business requirements | Minimize fields and enforce scope |
| Sensitive logging | Credentials or confidential data logged unnecessarily | Review approved logging design and sample synthetic output | Redact secrets and restrict log access |

ABAP's AUTHORITY-CHECK evaluates relevant authorization object fields; the application must handle the result and protect the intended business operation. Static analysis tools can identify candidates but cannot establish every business authorization failure.

## Exercise
Draw the data flow for a fictional order-read function. Locate the authorization decision, data retrieval, response creation and audit event. Define positive and negative tests on synthetic data. Compare code review evidence with runtime evidence. Do not upload proprietary code to public tools.

## Interview checkpoint
How would you distinguish an ATC finding from a validated vulnerability? Why is an input validation check not a substitute for object-level authorization?

Sources: [SAP ABAP authorizations](https://help.sap.com/docs/abap-cloud/abap-keywords-standard-abap/abap-authorizations), [SAP authorization checks](https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/c6e6d078ab99452db94ed7b3b7bbcccf/4ca0ac7a68243b9ee10000000a42189b.html), [OWASP ABAP Code Scanner](https://github.com/OWASP/abap-code-scanner).
