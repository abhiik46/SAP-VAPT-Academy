# Official hands-on practice guide

## Choose the correct environment
| Access route | Can learn | Cannot assume |
|---|---|---|
| SAP Learning self-paced material | concepts, guided reading, assessments | access to an actual SAP system |
| SAP Learning Hub practice system (if entitled) | assigned course exercises in specific SAP products | administrative privileges or security-testing permission |
| SAP BTP trial / permitted ABAP environment | cloud cockpit, ABAP Cloud development, RAP | classic ECC/S/4HANA Basis access or PFCG/SU01 practice |
| Offline exercises | diagrams, SQL basics, fictional role analysis | genuine SAP runtime behavior |

SAP's [account selection tutorial](https://developers.sap.com/tutorials/btp-cockpit-setup/) explains trial versus free tier. A productive account may include billable services; check cost and eligibility first. No payment commitment is required for this study plan. See [practice systems](https://learning.sap.com/practice-systems?page=1) for current entitlement. Use only your own or assigned training resources and approved exercises.

## Lab A — BTP trial
1. Read [Take a Tour of SAP BTP Trial](https://developers.sap.com/tutorials/cp-trial-quick-onboarding/). Follow current official onboarding if available for your account.
2. Identify global account, subaccount, region and service entitlement; record labels without credentials or personal IDs.
3. Draw account hierarchy and distinguish runtime from service plan. Do not provision a paid plan.
Expected: explain trial vs productive free tier. If access unavailable, use tutorial diagrams and mark simulated.

## Lab B — First ABAP application
1. Complete [Create an SAP BTP ABAP Environment Trial User](https://developers.sap.com/tutorials/abap-environment-trial-onboarding).
2. Follow [Create Your First ABAP Console Application](https://developers.sap.com/tutorials/abap-environment-console-application?embed=full), including its ADT prerequisites. Use a permitted own package and class.
3. Run the example, observe console output, then change a local variable and predict new output. Save your own code and sanitized result.
Expected: recognize class, method, activation and execution; explain why the classic REPORT example in module 03 is not the Cloud tutorial.

## Lab C — Data model and RAP
Follow [Create Database Table and Generate UI Service](https://developers.sap.com/tutorials/abap-environment-rap100-generate-ui-service?from=abap-rap-development-at-teched-2026), only after prerequisites and Lab B. Use fictional order data. Map table, CDS, service and generated UI; describe which layer handles persistence and which exposes data. Do not deploy beyond your authorized account or expose sensitive data.

## Lab D — Fiori
Read [Learning the Basics of SAP Fiori](https://learning.sap.com/courses/learning-the-basics-of-sap-fiori). If your permitted ABAP environment and role support it, follow [Create an SAP Fiori App and Deploy it to SAP BTP](https://developers.sap.com/tutorials/abap-environment-deploy-fiori-elements-ui). Check prerequisites and service cost; deployment optional. Otherwise document the tutorial's architecture without copying screenshots. Note frontend navigation vs backend authorization.

## Lab E — Classic Basis / authorization
Use an assigned SAP Learning Hub practice system or licensed organizational training sandbox where course instructions explicitly permit these actions. Follow SAPTEC or technical operations exercises and [role maintenance lesson](https://learning.sap.com/courses/technical-implementation-and-operation-i-of-sap-4hana-and-sap-business-suite/maintaining-user-authorizations-with-roles-and-profiles). Inspect permitted transactions described in workbooks 11 and 12. If access is unavailable, perform offline incident/role exercises instead. Never treat cloud trial as a replacement for classic runtime access.

## Lab F — HANA
Read [Installing and Administering SAP HANA](https://learning.sap.com/courses/installing-and-administering-sap-hana). Start with module 04's local SQL exercise. For genuine HANA, use course practice entitlement or an explicitly permitted HANA Cloud trial/free service if eligible; review [trial/free-tier guide](https://developers.sap.com/concepts/btp-trial-free-tier/) and cost before provisioning. Do not install an unlicensed server or assume the trial includes all administration functions.

Evidence template: product/version, tutorial URL, prerequisites, actions performed, expected vs observed, limitations, cleanup completed, status. No genuine SAP execution was performed by the guide author; these are learning instructions, not independently validated lab results.
