# Dependency vulnerabilities and licenses

## Objective

Identify known dependency risks and distribution obligations before accepting a change.

## Applicability

Dependency updates, software composition analysis (SCA), license policy, and release packaging. Include independent workspaces, build tools, and test dependencies in the scope decision.

## Acceptance criteria

- Analysis covers the resolved direct and transitive dependencies in scope. Missing inputs, scanner errors, and excluded graphs are distinguishable from a clean result.
- Vulnerability and license findings are evaluated against their respective project policies. Exceptions have a rationale and apply only to the reviewed dependency and condition.
- Distributed artifacts include required licenses, attribution, and notices, including for bundled components that package metadata may omit.

## Verification

Compare analyzed inputs with manifests and lockfiles. Check a representative policy violation and a near miss for an exception in a fixture. Inspect the [packaged artifact](../delivery/README.md) independently of scanner output.

## Notable tools

- **cargo-deny:** Check Rust advisories, sources, and licenses across each independent Cargo workspace. Scope license exceptions by crate and version.
- **Trivy:** Inspect multiple ecosystems. Confirm whether each scanner includes development dependencies. A package-specific license decision is not a global license exemption.

## References

OWASP DSOVS: [software composition analysis](https://github.com/OWASP/www-project-devsecops-verification-standard/blob/main/document/CODE-005-Software-Composition-Analysis-SCA.md) and [license compliance](https://github.com/OWASP/www-project-devsecops-verification-standard/blob/main/document/CODE-006-Software-License-Compliance.md).
