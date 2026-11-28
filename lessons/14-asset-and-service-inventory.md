# Lesson 14 — SAP attack-surface and service inventory
**Time:** 2 hours | **Lab:** synthetic inventory, no scanning.

## Theory (40 min)
Map the ERP product, software components, versions, system IDs, instances, clients, operating systems, database tenants, entry points and trust relationships. A host may contain multiple instances. SAP GUI, HTTP/OData, RFC and database protocols have distinct boundaries; ports alone are not proof of service identity. Use the approved inventory, administrator-provided service lists, diagrams and existing authorized scanner evidence. Reconcile discrepancies with owners. Unknown versions stay unknown.

## Exercise (55 min)
Fictional evidence: Q01 has an ABAP instance, one Fiori reverse proxy, one HANA database tenant, one integration endpoint and a second application instance recorded only in the change register. Populate [asset inventory](../templates/asset-inventory.csv). Mark the second instance as unverified, and document which owner can provide the evidence. Map internet-facing versus internal flows based on documented firewall policy, not guesses. For each component identify one security control and a verification method.

## Assessment (20 min)
Explain component version vs ERP version; why firewall evidence matters; why an instance number is not a port inventory; what makes an asset record authoritative; and why a discovery result is not necessarily a vulnerability. Pass 4/5. Notes 5 min.
References: [SAP Help](https://help.sap.com/), [OWASP CBAS](https://owasp.org/projects/core-business-application-security).
