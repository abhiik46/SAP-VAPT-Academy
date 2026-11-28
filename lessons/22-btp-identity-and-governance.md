# Lesson 22 — SAP BTP security architecture
**Time:** 2 hours | **Lab:** synthetic cloud trust model.

## Theory (40 min)
SAP BTP organizes services within account structures such as global accounts and subaccounts. Cloud security responsibilities depend on service, deployment and contract. Identity federation, platform role collections, application roles, service credentials, destinations and audit logs form distinct security boundaries. A platform administrator is not necessarily an authorized business user. Identity propagation and application authorization must be assessed separately.

## Exercise (55 min)
Create a fictional BTP landscape with development and production subaccounts, identity provider, application, destination and backend ERP. Identify who can deploy, administer services, read business data and manage integration. Draw a trust diagram and propose positive/negative checks using approved synthetic identities. Record separate evidence for platform role assignment and application behavior. Do not conduct active testing in SAP-hosted trials without explicit permission.

## Assessment (20 min)
Explain subaccount vs application, role collection vs business role, destination vs permission, shared responsibility and credential lifecycle. Pass 4/5. Notes 5 min.
References: [Architecting Security for SAP BTP](https://learning.sap.com/courses/architecting-security-for-sap-business-technology-platform), [SAP testing approval](https://userapps.support.sap.com/sap/support/knowledge/en/3080379).
