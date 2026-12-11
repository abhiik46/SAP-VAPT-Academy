# SAP GUI and Basis operations workbook

Use [SAP ABAP Platform Fundamentals](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals) and [Technical Implementation and Operation I](https://learning.sap.com/courses/technical-implementation-and-operation-i-of-sap-4hana-and-sap-business-suite). For system layout, read [Defining the ABAP Platform Landscape](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals/defining-the-abap-platform-landscape), [Exploring ABAP Application Processing](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals/exploring-abap-application-processing), and [Exploring the Data Structure](https://learning.sap.com/courses/introducing-sap-abap-platform-fundamentals/exploring-the-data-structure-of-sap-systems-based-on-abap-platform).

## 1. Understand what you are connecting to
NetWeaver is a technology platform family; AS ABAP and AS Java are different application server technologies. ABAP Platform underpins S/4HANA. Do not assume a modern S/4HANA landscape includes AS Java. ECC may run on databases other than HANA, while S/4HANA requires HANA. An SID identifies a system, an instance is a runtime/service grouping, and a client is a logical partition of application data within ABAP (some data is cross-client). A landscape is several systems with lifecycle responsibilities.

```mermaid
flowchart TD
 GUI[SAP GUI] -->|DIAG| D[ABAP dispatcher]
 Browser[Browser / Fiori] -->|HTTPS| W[Web Dispatcher if deployed]
 W --> I[ICM / HTTP services]
 I --> A[ABAP application runtime]
 D --> A
 A --> DB[(Database)]
 A <--> C[ASCS: message and enqueue services]
 Ext[External integration] -->|RFC where applicable| G[RFC Gateway]
 G --> A
```

This is a conceptual topology, not an exact deployment. Message service coordinates instances; enqueue service manages logical locks. Dialog processes handle interactive requests, background processes handle scheduled tasks, update processes persist queued updates, and spool processes handle output. An ICM handles internet communication; gateway handles RFC connectivity; SAProuter routes supported connections, while Web Dispatcher acts as a web reverse proxy. Use actual configuration rather than assuming port numbers. SAP GUI traffic may be protected with SNC; HTTPS uses TLS. They are not interchangeable.

## 2. First SAP GUI session
In authorized classic SAP training, obtain a connection entry and user from the instructor. In SAP Logon choose the provided system, enter the designated client, your user and password, and language. Never reuse production credentials or create unapproved connections. Observe the SAP Easy Access menu, command field and status bar. Choose System > Status to record permitted system information. Enter a permitted display transaction in the command field; /n ends the current transaction and starts another when followed by its code, /o opens a new session when followed by a code. Use Back and Exit as appropriate. Log off and avoid recording secrets. For Fiori, open the provided launchpad, identify apps/spaces/pages and note that app visibility is not proof of backend permission.

## 3. Display-oriented transaction workbook (classic AS ABAP)
Availability depends on release, deployment and role; not universal in public cloud. Even display screens may contain sensitive data. Follow the training instructor's restrictions; do not edit, activate services, release transports or execute jobs.

| Transaction | Purpose | Evidence/question |
|---|---|---|
| SM51 | Application server instances | Which instance is connected? |
| SM50 / SM66 | Local / system-wide work processes | What process types and statuses are present? |
| SM37 | Background jobs | Is the scheduled job finished, active or canceled? |
| ST22 | ABAP short dumps | What error category and time correspond to incident? |
| SM21 | System log | Is a system-level error correlated? |
| ST03N | Workload analysis | Is response time abnormal relative to baseline? |
| SM12 | Lock entries | Is a conflicting business lock present? Never delete locks for practice. |
| SM13 | Update requests | Are there failed updates? Do not repeat/delete. |
| RZ10 / RZ11 | Profiles / individual parameters | What is the configured versus effective value? Do not change. |
| SM59 | RFC destinations | What is the interface purpose and owner? Do not test without approval. |
| SICF | HTTP service administration | Which service is in scope? Do not activate/deactivate. |
| STMS | Transport management | Which target and import status are recorded? |
| SU01 / PFCG / SUIM | Users / roles / reporting | See authorization workbook. |
| SU53 | Failed authorization diagnosis | Capture promptly for own user; not a complete trace. |

## 4. Change lifecycle
Read [Maintaining SAP Systems](https://learning.sap.com/courses/technical-implementation-and-operation-ii-of-sap-4hana-and-sap-business-suite/maintaining-sap-systems-1) and [SAP System Landscape](https://learning.sap.com/courses/technical-implementation-and-operation-ii-of-sap-4hana-and-sap-business-suite/sap-system-landscape-1) (legacy Operation II material; check release).
Workbench requests generally carry repository development; Customizing requests generally carry client-specific settings (exceptions exist). A controlled route moves approved changes from DEV through QAS to PRD. Record request ID, description, owner, test evidence, approver, target, import result and remediation plan. A transport is not a database backup; reversal may need a corrective transport.

## 5. Practice cases with expected reasoning
- A background invoice job canceled at 09:15: inspect permitted SM37 job log; correlate ST22/SM21 if applicable; identify owner and dependencies; do not blindly rerun a job that might duplicate postings.
- A user reports a locked purchase document: inspect permitted lock information and contact owner; never delete a lock just to clear an error.
- Response time rose after deployment: compare time window, workload, work processes and change record; correlation is not proof of cause.
- Transport into QAS failed: collect return code/log and approval trail; ask Basis/development to resolve; never bypass quality gate.

Deliver: fictional or permitted system inventory, request-flow diagram, five transaction observations, one change record and one incident narrative. Clearly label all simulated data.
