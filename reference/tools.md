# SAP security tools and when to use them

| Tool or resource | Purpose | Boundary |
|---|---|---|
| SAP GUI / administration reports | Review classic ABAP configuration | Licensed, authorised account |
| ATC / CVA | Static ABAP analysis | Confirm availability and entitlement |
| OWASP ABAP Code Scanner | Code-review learning | Review code ownership and compatibility |
| SAPKiln | GUI-based security auditing | Approved sandbox, review project documentation |
| Burp Suite Community / browser devtools | HTTP/API inspection | Local synthetic app or explicitly authorised test |
| Wireshark | Network protocol analysis | Owned capture or approved trace, remove secrets |
| Nmap | Network service inventory | Approved ranges and scan windows only |
| Nessus / enterprise VM scanners | Version and configuration assessment | Validate SAP plugin coverage and false positives |
| Onapsis / SecurityBridge | SAP-specific commercial security platforms | Product evaluation and licensing |

Start with SAP administration and the architecture; a scanner cannot establish every business-role weakness. Tool compatibility and features change. See [OWASP CBAS](https://owasp.org/projects/core-business-application-security), [SAP Help](https://help.sap.com/), [PortSwigger Academy](https://portswigger.net/web-security).
