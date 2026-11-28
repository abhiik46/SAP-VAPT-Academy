# Lesson 6 — ABAP for security reviewers
**Duration:** 2 hours | **Lab:** pseudocode review, no ABAP runtime.

ABAP is an application programming language. Learn data types, internal tables, Open SQL, function modules, classes, CDS and RAP as applicable. Security reviewers need to trace untrusted inputs, sensitive operations, permissions, output and error handling. Static-analysis tools identify candidates; developers must verify semantics and impact. AUTHORITY-CHECK tests an authorization object, but the caller must handle the result correctly. Authorization checks need to match the actual object and action.

## Exercise
Review this language-neutral pseudocode (not executable ABAP):
```
receive request to display purchase order
determine organizational scope of authenticated user
if user is not permitted to read requested order:
    deny request and log minimal event
otherwise:
    retrieve only necessary fields using bound query parameters
    return data
```
Identify where authentication, authorization, parameter binding and logging occur. Write five positive/negative tests. Explain why input validation alone does not prevent broken access control. Compare static review, runtime validation and business-role evidence. Do not use production code or data.

## Assessment
Define ABAP, Open SQL, ATC, CVA and authorization check. Explain why a successful static scan is not proof of security. Pass: 5 of 6. Suggested timing: reading 40 min, exercise 55 min, assessment 20 min, notes 5 min.
References: [SAP developer tutorials](https://developers.sap.com/tutorial-navigator/), [SAP Help](https://help.sap.com/), [OWASP ABAP Code Scanner](https://github.com/OWASP/abap-code-scanner).
