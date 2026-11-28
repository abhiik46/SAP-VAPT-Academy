# RFC trust and Gateway configuration weaknesses

**Scope:** configuration risk class, not a universal CVE. Reviewed 2026-11-28.

RFC provides remote function communication. RFC destinations, network segmentation, gateway external-program policy, service identity and application authorization are separate controls. SAP documents secinfo for external program start restrictions and reginfo for registration restrictions. SAP Gateway for OData is distinct.

```mermaid
flowchart LR
 I[Approved integration] --> G[RFC Gateway policy]
 G --> A[Application identity and function authorization]
 A --> B[Authorized business operation]
```

## Assessment
Request redacted approved destination inventory, business purpose, accountable owner, effective gateway policy, authorized program inventory, network controls and relevant role evidence. Compare each with the version-specific SAP guide. An unrestricted or undocumented rule may be a risk hypothesis; determine actual applicability and approved exceptions. Do not use an unapproved external program or modify a production ACL.

| Review | Evidence |
|---|---|
| Destination ownership | Approved inventory and lifecycle record |
| Identity | Account type and approved privilege scope |
| Start / registration policy | Effective version-matched security files |
| Trust boundaries | Approved network and system trust design |
| Monitoring | Configured gateway logs and event review |

## Remediation
Restrict external-program and integration permissions according to documented business need; stage changes through Basis and application owners. SAP recommends identifying required programs through authorized logging before tightening policies. Verify legitimate business integration and approved restrictions after change. Unexplained registration or start events merit authorized investigation, not automatic attribution.

## Interview checkpoint
Explain the difference between gateway policy and RFC function authorization. Why must integration regression testing precede closure?

Sources: [SAP Gateway security parameters](https://help.sap.com/docs/ABAP_PLATFORM_NEW/621bb4e3951b4a8ca633ca7ed1c0aba2/48ad5b358bc96744e10000000a421937.html), [SAP external program security settings](https://help.sap.com/saphelp_snc700_ehp01/helpdata/en/48/b2096b7895307be10000000a42189b/content.htm?no_cache=true).
