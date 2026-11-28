# Lesson 18 — ABAP secure code review
**Time:** 2 hours | **Lab:** synthetic pseudocode.

## Theory (40 min)
Review code for data flow from input to sensitive operations, backend authorization, database interaction, output encoding and logging. ABAP AUTHORITY-CHECK results must be interpreted correctly and aligned with the protected business operation. Prefer appropriate static SQL or safe parameter binding over unsafe dynamic construction. Review called functions and authorization context. ATC and CVA can identify potential issues; validate context and false positives with developers. Cloud ABAP restrictions and supported language features differ.

## Exercise (55 min)
Review a fictional order-processing design: identity is known; the service verifies organization and requested action before selecting necessary fields, uses a bound query and writes a redacted audit event. Draw the data-flow diagram, identify trust boundaries, propose six tests for expected allowed and denied paths, and document risks if any control is absent. Review only code you own or are authorized to inspect; do not upload proprietary ABAP to public tools.

## Assessment (20 min)
Explain the purpose of AUTHORITY-CHECK, why static analysis is not proof, distinction between validation and authorization, dynamic SQL risk and appropriate error/log handling. Pass 4/5. Notes 5 min.
References: [SAP Help](https://help.sap.com/), [OWASP ABAP Code Scanner](https://github.com/OWASP/abap-code-scanner), [OWASP ASVS](https://owasp.org/projects/ASVS).
