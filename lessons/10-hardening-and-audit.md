# Lesson 10 — Security hardening and audit evidence
**Duration:** 2 hours | **Lab:** synthetic configuration comparison.

## Theory (40 min)
A baseline specifies approved controls, scope, rationale, exception and verification method. Use SAP Security Baseline Template (KBA 2253549), the applicable product security guide and organizational standards. RZ10 and RZ11 relate to classic ABAP profile maintenance and inspection respectively. Compare effective values, instance scope and persistence; do not assume a default is an approved setting. Security Audit Log configuration, retention and access depend on release and requirements.

## Exercise (55 min)
Create a fictional review of password policy, privileged access, HTTP service inventory, audit logging and transport restrictions. For each, record approved requirement, source/version, observed evidence, owner and status. Example: baseline requires an approved log-retention period; observed evidence unavailable; status unknown rather than failed. A separately evidenced mismatch is a finding; request remediation through change management, followed by regression testing.

## Assessment (20 min)
Explain baseline vs default, effective vs persistent settings, why a screenshot may be insufficient, how exceptions are documented and how to retest. Pass 4/5. Notes 5 min.
References: [SAP Security Baseline Template](https://userapps.support.sap.com/sap/support/knowledge/en/2253549), [SAP Help](https://help.sap.com/). Full baseline access may require credentials.
