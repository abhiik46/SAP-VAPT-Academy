# Lesson 19 — SAP HANA database security
**Time:** 2 hours | **Lab:** fictional evidence | **Prerequisite:** authorization fundamentals.

## Architecture and controls (40 min)
HANA is a database platform, not an ERP application. Distinguish on-premises HANA from HANA Cloud; administration responsibilities and available features differ. In multitenant deployments distinguish system database from tenant databases. Review identity, system privileges, object privileges, analytic privileges where relevant, role grants, connectivity, encryption, audit and recovery. Database authorization and ABAP business authorization are separate layers. A database role name alone does not prove least privilege.

## Exercise (55 min)
A fictional tenant has application runtime, reporting, DBA and backup identities. Build a matrix of legitimate actions, schemas, owners and approval requirements. A reporting role has a hypothetical write grant contrary to approved requirements: record a finding with supporting synthetic grant evidence; identify downstream dependencies before changing it. A second tenant has no audit export: mark unknown. Ask for version, effective grants, audit policies, retention, encrypted connectivity and restore evidence. Use the [HANA checklist](../checklists/hana-btp.md).

## Assessment (20 min)
Explain tenant vs system database, object vs system privilege, why audit evidence is required, why ABAP roles do not automatically constrain direct SQL access, and why encryption does not prevent excessive privilege. Pass 4/5. Notes 5 min.
References: [HANA Platform auditing](https://help.sap.com/docs/SAP_HANA_PLATFORM/b3ee5778bc2e4a089d3299b82ec762a7/ddcb6ed2bb5710148183db80e4aca49b.html), [HANA Cloud audit recommendations](https://help.sap.com/docs/hana-cloud-database/sap-hana-cloud-sap-hana-database-security-guide/best-practices-and-recommendations-for-creating-audit-policies).
