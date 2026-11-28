# Lesson 3 — SAP Basis: system, client and instance
**Duration:** 2 hours | **Prerequisite:** Lessons 1–2 | **Lab:** synthetic.

## Concepts (40 min)
Basis is the technical administration discipline for SAP systems. A system has a system ID (SID). An instance is a group of running services with an instance number on a host; a system may have multiple application server instances. A client is a logical data/administrative partition inside an ABAP system, not a separate VM or database. Some repository and configuration data are cross-client; client separation does not replace authorization and infrastructure boundaries.

A typical ABAP instance includes a dispatcher and work processes; central services can include a message server and enqueue service. The dispatcher distributes work. Work processes execute requests; types include dialog, background, update and spool. ICM handles supported internet protocols. RFC Gateway supports RFC communication; SAP Gateway for OData is distinct.

```mermaid
flowchart TD
 S[SAP system: fictional SID Q01] --> A[Application instance A]
 S --> B[Application instance B]
 S --> C[Central services]
 A --> W[Dispatcher and work processes]
 A --> I[ICM]
 A --> R[RFC Gateway]
 B --> DB[(Shared database)]
 W --> DB
 DB --- X[Logical client 100]
 DB --- Y[Logical client 200]
```
Conceptual diagram: not physical schema. Deployment shapes vary.

## Exercise (55 min)
Given fictional system Q01, instances 00 and 01, clients 100 and 200, create separate rows for systems, instances and clients. Add the owner, environment and evidence reference. Explain why an IP inventory alone cannot tell you which clients exist. Draft questions for a Basis administrator: component versions, active interfaces, approved transport routes, audit settings and integration owners. In an authorised sandbox only, ask the administrator for redacted System Status and instance inventory; do not modify configuration.

## Assessment (20 min)
Explain SID vs instance number vs client, ICM vs RFC Gateway, and what a dispatcher does. Explain why cross-client data needs authorization. Answers are in the concepts above. Pass: correctly explain all four distinctions and inventory at least five objects. Final 5 min: update notes.
References: [Landscape](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals/defining-the-abap-platform-landscape), [Clients](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals/introducing-the-concept-of-clients).
