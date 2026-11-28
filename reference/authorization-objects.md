# SAP authorization object reference — beginner review guide

Reviewed 2026-11-28. The following are examples in classic ABAP; field values, check behavior and availability are product/release-dependent. An object assignment alone is not evidence of exploitability or an effective privilege. Use official object documentation and the approved business role matrix.

| Object | General purpose | Evidence question |
|---|---|---|
| S_TCODE | Transaction start authorization | Is transaction access approved, and are underlying business checks present? |
| S_RFC | RFC function access | Are effective function permissions limited to the integration purpose? |
| S_RFCACL | Trusted RFC logon authorization | Is trusted access explicitly approved and scoped? |
| S_TABU_DIS | Table access by authorization group | Are effective groups and operations justified? |
| S_DEVELOP | Development environment permissions | Is development access appropriate for environment and role? |
| S_USER_AUT | Authorization administration | Is administration separated and change-controlled? |

## How to assess
Request a redacted role export and business-role requirements through approved owners. Evaluate object, fields, activities, organizational limits, combined role effects and runtime checks. Use positive and negative tests on approved seeded objects, not arbitrary transactions or records. A broad role name does not establish its effective permissions. Distinguish classic ABAP authorization from BTP role collections and database grants.

## References
- [SAP authorization checks](https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/c6e6d078ab99452db94ed7b3b7bbcccf/4ca0ac7a68243b9ee10000000a42189b.html)
- [SAP RFC authorizations](https://help.sap.com/docs/ABAP_PLATFORM_NEW/c495ada972d045b2be2869f5573af8e7/488de31b81cd0e27e10000000a421937.html)
- [SAP S_TABU_DIS documentation](https://help.sap.com/saphelp_snc700_ehp01/helpdata/en/1e/e867408cd59b0ae10000000a155106/content.htm)
- [SAP development authorization checks](https://help.sap.com/saphelp_snc700_ehp04/helpdata/en/52/67167f439b11d1896f0000e8322d00/content.htm)
