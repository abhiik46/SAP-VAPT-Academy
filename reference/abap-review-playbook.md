# ABAP and SAP application security review

Use only code you own or have authorization to review. Review the version-specific ABAP language and framework documentation. This is a reviewer workflow, not executable ABAP or an exploit collection.

## Trace the operation
For each business operation, locate entry point, authenticated identity, organizational scope, object ownership, authorization object and fields, return-code handling, sensitive data retrieval, output and audit. Check permissions again when calling a sensitive function if its interface requires independent authorization. A menu-level check alone is insufficient.

## Review matrix
| Review item | Expected property | Evidence |
|---|---|---|
| AUTHORITY-CHECK | Correct object/fields and result handled before the protected action | Approved code review and seeded tests |
| SQL | Query structure not controlled by untrusted data | Static SQL / appropriate binding and data flow |
| UI output | Encoding appropriate for rendering context | Review and benign regression |
| RFC / HTTP entry point | Identity and operation permissions enforced | Approved service metadata, role evidence |
| Error handling | No unnecessary sensitive output | Controlled negative test |
| Logging | Minimal relevant event, no credentials | Synthetic event and retention policy |
| Custom extensions | Independent review of nonstandard logic | ATC/CVA triage and developer sign-off |

ATC and CVA results are leads. Determine reachability, required privileges, impact and compensating controls before accepting a finding. Do not send proprietary ABAP source to public scanners. Cloud ABAP APIs and language restrictions differ from classic ABAP.

## Review exercise
A fictional service reads purchase orders. A reviewer observes that the service checks a reader role but does not establish ownership or organizational scope. Write a hypothesis, specify approved seeded records and identity pairs, and define expected denial and allowed positive control. A source review alone may demonstrate a design defect, while runtime impact still requires approved validation.

References: [ABAP authorization concept](https://help.sap.com/docs/ABAP_PLATFORM_NEW/864321b9b3dd487d94c70f6a007b0397/7e2a132eaaab4b4dbbf78aa846a260b6.html), [SAP authorization checks](https://help.sap.com/docs/ABAP_PLATFORM_NEW/ad77b44570314f6d8c3a8a807273084c/4ca0ac7a68243b9ee10000000a42189b.html), [OWASP ABAP Code Scanner](https://github.com/OWASP/abap-code-scanner), [CAP-level authorization](https://cap.cloud.sap/docs/guides/security/authorization).
