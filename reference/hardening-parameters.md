# SAP security hardening parameter reference

**Reviewed 2026-11-28.** This is a review guide, not a universal configuration baseline. Compare effective values against exact kernel/release documentation, applicable SAP Notes and approved organization policy. Parameter defaults, legal values, profile scope and security-policy overrides vary. Do not copy numeric recommendations into production.

| Parameter / setting | Control intent | Review question |
|---|---|---|
| login/min_password_lng | Minimum password length | Does effective policy satisfy approved requirements, including policy overrides? |
| login/fails_to_user_lock | Failed-logon locking | Is lockout policy aligned with identity design and business availability? |
| login/failed_user_auto_unlock | Automatic unlock policy | Is lifecycle and recovery governed by approved policy? |
| login/no_automatic_user_sapstar | Emergency-user behavior | Is emergency access deliberately governed and audited? |
| login/password_downwards_compatibility | Password compatibility behavior | Is legacy compatibility justified and reviewed against release guidance? |
| login/password_hash_algorithm | Password hash generation policy | Is effective configuration supported by the kernel and current vendor guidance? |
| rdisp/gui_auto_logout | GUI inactivity handling | Is the idle limit approved for GUI sessions? HTTP sessions are separate. |
| gw/sec_info | Gateway external-program start policy file | Is effective policy and approved inventory evidenced? |
| gw/reg_info | Gateway external-program registration policy file | Is registration policy restricted to approved business needs? |
| Security Audit Log configuration | Security event selection and recording | Are audit filters, storage, retention and access approved and verified? |

## Assessment workflow
1. Establish exact version, kernel, instance, client and owner.
2. Obtain approved baseline, versioned parameter documentation, policy overrides and exception evidence.
3. Request read-only RZ11 effective value and RZ10 persistent configuration as applicable; confirm scope and whether dynamic changes persist. Do not change settings.
4. Record expected, observed, evidence timestamp, applicability and approval. Missing evidence = unknown, not automatically failed.
5. Owner designs corrective change, dependency review, rollback and functional regression test. Retest effective values and documented behavior.
6. Publish only sanitized examples, never system-specific configuration exports.

## Audit note
Audit configuration is release dependent. Use vendor-supported interfaces and authorized sample events rather than relying solely on one profile flag. Confirm retention and log access against business and legal policy.

Sources: [SAP NetWeaver 7.52 logon/password parameters](https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/f7dd32926c1c4fcf889a4303d833a22b/4ac3f18f8c352470e10000000a42189c.html), [gateway security files](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7d5f6107f14b48109f4c0624548ccfe1/a2a8c3d8aab14b8e9d21836a1e89af1d.html), [Security Audit Log](https://help.sap.com/docs/ABAP_PLATFORM_NEW/025d1fb2f02c42c097f04f45df09106a/9751acc340474445ade287ff397706b9.html), [SAP Security Baseline Template](https://userapps.support.sap.com/sap/support/knowledge/en/2253549).
