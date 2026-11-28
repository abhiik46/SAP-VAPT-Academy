# Synthetic evidence pack

All identifiers and records below are invented for learning. They do not describe a real customer or successful real-world attack.

## Inventory
| Asset | Environment | Component | Version evidence | Owner |
|---|---|---|---|---|
| QAS-APP | QAS | S/4HANA ABAP | Not supplied | Basis |
| QAS-WEB | QAS | Fiori HTTP service | Not supplied | App team |
| QAS-DB | QAS | HANA | Not supplied | DBA |
| QAS-INT | QAS | Connector integration design | Not supplied | Cloud team |

## Configuration records
| ID | Approved requirement | Observed synthetic record |
|---|---|---|
| C01 | Reporting role has read-only scope | Approved-role export shows write grant on business table (hypothetical) |
| C02 | 90-day audit retention per company policy | Owner supplied effective retention evidence: 30 days (hypothetical) |
| C03 | Approved connector resources only | No effective resource export supplied |

## Application test records
| ID | Fictional identity/action | Expected | Observed |
|---|---|---|---|
| A01 | Buyer reads own order | Allow | Allowed |
| A02 | Buyer approves own order | Deny, no change | Allowed; synthetic state changes pending to approved |
| A03 | Manager approves assigned pending order | Allow | Allowed |
| A04 | Manager attempts cross-organization read | Deny | Denied; no data returned |

The Python lab is a secure reference model, not a reproduction of these fictional failing results.

## Advisory records
| ID | Input | Evidence |
|---|---|---|
| V01 | Scanner claims CVE-2025-31324 applies | No AS Java component evidence or version supplied |
| V02 | Owner claims all SAP patches installed | No note applicability or correction records supplied |

Read the [Canadian Cyber Centre advisory](https://www.cyber.gc.ca/en/alerts-advisories/vulnerabilities-impacting-sap-netweaver-cve-2025-31324-cve-2025-42999). Record actual advisory scope separately from the fictional assets.

## Simulated retest evidence
After a hypothetical approved correction, A02 is denied with no state change; A03 continues to succeed; A04 remains denied. DBA and audit configuration retests have not been performed. No genuine SAP runtime was used.
