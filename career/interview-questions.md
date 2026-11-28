# SAP VAPT interview question bank
Use these model answers as reasoning prompts, not memorized scripts. Never claim production experience based on synthetic practice.

| Question | Model answer |
|---|---|
| 1. What is SAP VAPT? | A scoped assessment of SAP infrastructure, application, business access, integrations and data controls, with evidence-based validation and remediation. |
| 2. ECC vs S/4HANA? | ECC supports release-dependent database stacks; S/4HANA uses HANA. Confirm edition and component versions. |
| 3. SID vs client vs instance? | System identifier, logical ABAP partition, and group of runtime services, respectively. |
| 4. Dispatcher vs work process? | Dispatcher coordinates requests; work processes execute assigned work. |
| 5. RFC vs OData? | Remote SAP function communication versus structured HTTP data service protocol. |
| 6. RFC Gateway vs SAP Gateway? | RFC communication/external program controls versus OData service infrastructure. |
| 7. What are secinfo and reginfo? | Gateway policies governing external program starts and registration; review effective policies against release guidance. |
| 8. What is PFCG? | Classic ABAP role administration and authorization maintenance. |
| 9. What is SU53? | Analysis of recent failed authorization checks in relevant context; not a complete permission audit. |
| 10. What is an authorization object? | A structure of fields used by application authorization checks. |
| 11. How do you assess SoD? | Map actual business operations, review combined permissions and compensating controls; conflicts are not proof of fraud. |
| 12. How do you assess profile parameters? | Compare approved version-specific baseline with effective values and evidence, then document exceptions. |
| 13. Fiori tile hidden; is access secured? | Not necessarily. Verify backend service and business authorization independently. |
| 14. BOLA vs function-level access? | Access to a specific record versus permission to invoke an action. Both need tests. |
| 15. What does CSRF protection do? | Protects relevant state-changing browser requests; it does not replace authorization. |
| 16. How do you validate a scanner CVE? | Map exact component/release and applicable SAP Note, confirm evidence, exposure and correction status. |
| 17. CVSS vs KEV vs EPSS? | Technical severity, known exploitation listing, and estimated exploitation probability. |
| 18. SAP HANA vs ABAP permissions? | Database and application authorization are separate boundaries. |
| 19. How do ATC and CVA help? | Static code review and vulnerability candidates; confirm context, findings and corrections with developers. |
| 20. Web Dispatcher vs SAProuter? | HTTP(S) routing/proxy versus SAP network routing according to policy. |
| 21. What is BTP? | SAP platform for applications, integration and services; review subaccounts, identities and service-specific responsibility. |
| 22. What does Cloud Connector do? | Provides controlled connectivity from BTP to selected internal resources through a protected connection. |
| 23. Can I pentest a BTP trial? | Trial access is not testing authorization; obtain applicable owner and provider approvals. |
| 24. How do you scope a SAP pentest? | Written systems, clients, accounts, approved methods, dependencies, windows, stop conditions and data handling. |
| 25. Patch applied: incident resolved? | No. If compromise is suspected, assess incident evidence and persistence separately. |
| 26. What makes a finding defensible? | Requirement, applicability, observed evidence, expected outcome, risk, remediation and retest. |
| 27. How would you test procurement approval? | With authorized seeded accounts and records, compare approved and denied actions, state and logs. |
| 28. How do you report an unknown version? | Unknown applicability; request authoritative version and patch evidence. |
| 29. When do you stop testing? | Unexpected impact, out-of-scope dependency, sensitive data or any agreed stop criterion; notify the contact. |
| 30. What makes a SAP security expert? | SAP architecture and business knowledge, safe technical testing, repeatable evidence, communication, and genuine supervised practice. |

## Scenario interview
A scanner reports a critical AS Java vulnerability on a system labelled S/4HANA. Explain how you confirm whether AS Java is present, map the relevant note, request correction evidence, assess exposure and decide whether incident response is warranted. Do not assume the scanner or system label is authoritative.

References: [lessons](../lessons/README.md), [methodology](../methodology/engagement-workbook.md), [course paths](../learning/README.md).
