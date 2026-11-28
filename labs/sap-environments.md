# Genuine SAP laboratory collection — access and installation paths

**Reviewed 2026-11-28.** Genuine SAP runtime exercises are supplied as reproducible guides, not claimed as executed. An SAP CAP local development project is provided separately. No SAP account, licensed sandbox or SAP runtime is accessible to the maintainers for validation in this release.

## Choose the right environment

| Path | What it actually provides | Requirements | Allowed learning |
|---|---|---|---|
| Local SAP CAP | Genuine SAP development framework, not S/4HANA | Supported Node.js, npm, local dependencies | Own application, roles, OData, regression |
| BTP ABAP Environment trial | SAP cloud ABAP development environment if available | SAP account, regional entitlement, Eclipse ADT | Official development tutorials only unless additional testing approval is granted |
| SAP Learning Hub practice systems | Course-specific live systems | Eligible subscription and enrollment | Course exercises under provider terms |
| Licensed isolated employer/partner system | Actual ABAP/S/4HANA/HANA as provisioned | License, owner, written scope, test data, isolated network | Approved security assessment and remediation |
| Existing licensed ABAP developer trial | Previously acquired instance, if still licensed | Existing valid entitlement, compatible hardware | Only permitted local learning |

SAP announced that starting November 17, 2026, the ABAP Cloud Developer Trial would no longer be downloadable from Docker Hub and the corresponding Cloud Appliance template would cease to be available for creation. Do not use unofficial mirrors, leaked images or shared credentials. A cloud trial is not an on-premises Basis laboratory.

## BTP ABAP guided setup (development only)
1. Read the [BTP trial overview](https://developers.sap.com/concepts/btp-trial-accounts/) and [onboarding tutorial](https://developers.sap.com/tutorials/hcp-create-trial-account).
2. Create a trial account yourself; confirm region, expiry, quota and terms. Do not enter payment details without understanding billing.
3. Follow [Create an ABAP Environment Trial User](https://developers.sap.com/tutorials/abap-environment-trial-onboarding) if the service is offered in your account.
4. Install supported Eclipse and ADT following SAP instructions; [create an ABAP Cloud Project](https://developers.sap.com/tutorials/abap-environment-create-abap-cloud-project).
5. Follow the official [Fiori elements and RAP course](https://learning.sap.com/courses/getting-started-with-creating-an-sap-fiori-elements-app-based-on-an-odata-v4-rap-service). Use only your own sample namespace and synthetic data.
6. Record account type, service version if available, tutorial result and permitted scope. Remove sample resources per the tutorial and provider terms.
No probing of SAP-managed infrastructure or shared tenants. If entitlements are absent, stop and use local CAP or licensed access.

## Learning Hub
Use [practice systems support](https://learning.sap.com/helpcenter/learninghub-subscription/practice-systems). Select a Basis, authorization or HANA course with practice access; verify cost and availability. Follow the course rather than running security tools. Document the lesson and actual environment, not vendor-provided course answers.

## Licensed isolated system
Ask the SAP owner for the supported installation media, licensing, sizing and release-specific installation guide. Obtain written scope, backup/snapshot and rollback plan, admin and test identities, synthetic data, and isolated network. Install using the product-specific guide with a qualified Basis administrator. Do not expose the lab publicly. Confirm system status, health, versions, time synchronization, logs and recoverability before tests. See [sandbox workbook](sandbox-workbook.md).

## Sources
- [SAP announcement](https://community.sap.com/t5/technology-blog-posts-by-sap/discontinuation-of-the-abap-cloud-developer-trial/ba-p/14517552)
- [SAP BTP trial environments](https://developers.sap.com/tutorials/cp-trial-quick-onboarding/)
- [SAP testing approval process](https://userapps.support.sap.com/sap/support/knowledge/en/3080379)
- [CAP security](https://cap.cloud.sap/docs/guides/security/)
