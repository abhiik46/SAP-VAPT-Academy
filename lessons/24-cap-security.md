# Lesson 24 — SAP CAP application security
**Time:** 2 hours | **Lab:** local development only.

## Theory (40 min)
CAP (Cloud Application Programming Model) provides application and service development facilities. Its user and role model allows application authorization to be defined and tested. Local mock identities are useful for controlled development but must not be mistaken for production authentication. Verify authentication, service-level authorization, object-level restrictions, custom handler logic and error/audit behavior. Test using the framework's supported methods for the chosen runtime.

## Exercise (55 min)
Follow the [CAP getting started](https://cap.cloud.sap/docs/get-started/) and [CAP authentication](https://cap.cloud.sap/docs/guides/security/authentication) guides in an isolated local environment. Use the official mock-user testing guidance with synthetic data; define intended reader and editor permissions. Test expected allowed and denied actions, document exact runtime version, test outcomes and cleanup. If installation is unavailable, use the synthetic Python role lab and mark CAP runtime practice pending. This CAP deployment has not been tested by the repository maintainers.

## Assessment (20 min)
Explain mock identity vs real authentication, service vs object authorization, why custom handlers need review, why test data should be synthetic and why deployment profiles matter. Pass 4/5. Notes 5 min.
References: [CAP users and roles](https://cap.cloud.sap/docs/guides/security/cap-users), [CAP authorization](https://cap.cloud.sap/docs/guides/security/authorization).
