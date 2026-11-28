# Lesson 16 — SAP web authentication and session security
**Time:** 2 hours | **Lab:** authorized local or purpose-built training application only.

## Theory (40 min)
Fiori applications use browser sessions and may integrate identity providers or reverse proxies. Authentication, session handling, transport security and authorization are independent controls. Test account lifecycle, logout behavior, session expiration, cookie protection, error messages, and whether protected resources require identity. Exact mechanisms vary by deployment; inspect product documentation. OWASP WSTG and ASVS help frame test cases but do not replace SAP authorization checks.

## Exercise (55 min)
Use a purpose-built PortSwigger Academy authentication/session lab or your own local learning application; follow its lab instructions and terms. Define anonymous and authorized accounts and expected access. Observe the login and logout flow in browser developer tools without recording secrets. Confirm whether an approved protected page denies anonymous requests and whether logout invalidates access as specified. Record expected/observed result and relevant configuration; avoid repeated attempts or production testing. Use [test matrix](../templates/test-matrix.csv).

## Assessment (20 min)
Explain authentication vs authorization, browser cookie vs server session, why TLS matters, why logout must be verified, and why status codes alone are insufficient. Pass 4/5. Notes 5 min.
References: [OWASP WSTG](https://wstg.owasp.org/), [OWASP ASVS](https://owasp.org/projects/ASVS), [PortSwigger Academy](https://portswigger.net/web-security).
