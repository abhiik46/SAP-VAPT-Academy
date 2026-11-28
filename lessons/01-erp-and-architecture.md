# Lesson 1 — ERP and SAP architecture
Time: 2 hours. No SAP access required.

## Learn (30 min)
ERP means enterprise resource planning. It integrates business workflows, such as purchasing, sales and finance. SAP is the vendor and family of products; S/4HANA is an ERP product, HANA is a database, ABAP is a programming language, Fiori is a user experience, and BTP is a cloud platform. NetWeaver AS ABAP and AS Java are distinct application server technologies. Modern S/4HANA runs on HANA and ABAP Platform; older ECC deployments can use other supported databases.

## Architecture (30 min)
```mermaid
flowchart TD
 U[Browser / Fiori] -->|HTTPS| W[Web Dispatcher or reverse proxy, optional]
 W --> G[HTTP / OData services]
 S[SAP GUI] -->|SAP GUI protocol| A[ABAP application server]
 G --> A
 A --> D[(HANA database)]
 A --> R[Authorised integration via RFC]
```
This is a simplified example; topologies vary. RFC Gateway is not the same as SAP Gateway for OData. The database should not generally be directly accessible from ordinary user networks.

## Exercise (40 min)
A fictional company has a buyer, manager and finance clerk. The buyer creates a purchase request, manager approves it, and finance processes payment. Draw a DEV/QAS/PRD landscape and the above request flow. Make a table of allowed actions for each role. Mark trust boundaries and three risks: exposed application, excess authorisation, unpatched component. For each, propose a preventive control and evidence to check it. Do not use real enterprise data.

## Assessment (15 min)
1. Is HANA an ERP product?
2. Which layer enforces business permissions?
3. Why separate DEV and PRD?
4. What is the difference between RFC Gateway and SAP Gateway?
5. Why is an ordinary employee approving their own payment a risk?

## Answers
1. No, it is a database platform. 2. Application layer; database permissions are another boundary. 3. Limit unauthorised changes and cross-environment exposure. 4. RFC communication versus OData service infrastructure. 5. Segregation of duties and fraud risk.

Pass: 4/5 and a reviewed diagram. Spend the final 5 minutes recording mistakes. Next: weeks 1–2 in ROADMAP.md.
