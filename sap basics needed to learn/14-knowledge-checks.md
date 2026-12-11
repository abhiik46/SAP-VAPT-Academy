# Knowledge checks and answer key

Answer before reading the model answers. Score 0 incorrect, 1 partial, 2 correct with explanation. Suggested pass 80% per stage, and complete corresponding study artifacts. Repeat missed items with the linked course.

| Stage | Question | Model answer |
|---|---|---|
| ERP | Why use ERP? | Integrate business records and processes across functions, e.g. receipt and accounting. |
| ERP | Master vs transaction data? | Relatively persistent business entities vs event records, such as supplier vs invoice. |
| ERP | ECC vs S/4HANA? | Different ERP generations; S/4HANA requires HANA and redesigned models. |
| ERP | Why separate receipt and payment? | Independent duties reduce error/fraud risk; policy determines exact controls. |
| Basis | SID vs client vs instance? | System identifier vs logical data partition vs runtime service grouping. |
| Basis | Dispatcher vs gateway? | Dispatcher allocates ABAP work; gateway supports RFC connectivity. |
| Basis | ASCS? | Central services including message and enqueue services. |
| Basis | DIAG vs HTTPS? | Native SAP GUI protocol vs HTTP protected by TLS. |
| Basis | Which first for canceled job? | Permitted job status/log in SM37, then relevant logs/dumps. |
| Basis | Transport vs backup? | Controlled change propagation vs recoverable data/system copy. |
| ABAP | Internal table vs DB table? | In-program collection vs persisted database structure. |
| ABAP | CDS vs RAP? | Data modeling/semantics vs business object and service development model. |
| ABAP | Cloud vs classic ABAP? | Cloud development restricts language and interfaces; classic code may be incompatible. |
| HANA | In-memory means no persistence? | No; persistence supports recovery. |
| HANA | RTO vs RPO? | Target recovery time vs acceptable data loss measured in time. |
| HANA | DB privilege equals ERP role? | No; distinct authorization layers. |
| Fiori | Tile visible means edit permitted? | No; runtime backend checks remain necessary. |
| Integration | RFC vs IDoc? | Remote function interface vs structured business message. |
| Integration | What does OData expose? | Structured entities, metadata and supported service operations over HTTP. |
| BTP | Entitlement vs role? | Availability/quota for service plans vs identity permissions. |
| BTP | Cloud Connector purpose? | Controlled connectivity to configured resources in a connected network. |
| BTP | Trial vs free tier? | Different account/service models; productive free-tier account may also support paid services. |
| Security | Authentication vs authorization? | Identity verification vs permission decision. |
| Security | Object vs field/value? | Object groups fields; values specify granted scope. |
| Security | SU53 sufficient for all errors? | No; failed-check context is limited; corroborate when authorized. |
| Security | Why avoid broad role fixes? | They may grant unrelated access and create new risk. |
| Security | Joiner/mover/leaver controls? | Approved minimal access; update/remove obsolete access; revoke on exit. |
| Capstone | User can view but not save? | Capture context, check intended access and relevant authorization evidence, request approved minimal correction. |
| Capstone | Failed import in QA? | Review import logs and owners; resolve before approved production release. |
| Capstone | What evidence proves hands-on work? | Actual environment, version, authorized action and sanitized observed outcome, not a simulated screenshot. |

Scenario: a supplier invoice is duplicated after a job failure. Explain why rerunning a failed job without checking business state is risky; identify appropriate owners and evidence. A strong response differentiates job execution, posting state, authorization and change history; no unapproved rerun. Score 0–4: evidence, owner, business risk, safe next step.
