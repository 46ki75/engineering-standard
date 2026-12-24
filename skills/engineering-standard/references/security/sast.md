# Static application security testing (SAST)

## Objective

Give developers actionable feedback about security defects in application code before release.

## Applicability

When selecting or evaluating application security checks, assess the languages and frameworks in use. Workflow linting, secret detection, and dependency scans do not establish application coverage.

## Acceptance criteria

- Analysis runs automatically on the changes covered by project policy. Supported application code is analyzed and omissions are explicit.
- Developers can identify the affected code, review findings, and see whether the policy passed. Failed, skipped, and incomplete scans do not count as clean results.

## Verification

Inspect the configured triggers and a recent completed analysis for the relevant revision. Compare analyzed languages and files with the project inventory. Check how failures and findings appear to reviewers. If the necessary analysis results are unavailable, report coverage as unverified.

## Notable tools

- **[GitHub CodeQL](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning) (preferred):** Use where available for the project's languages. [Default setup](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning) can run without a checked-in workflow. Verify results in GitHub, not just the presence of configuration.
- **Semgrep:** An alternative for supported stacks or projects with existing custom rules and CI integration.

## References

[OWASP DSOVS: static application security testing](https://github.com/OWASP/www-project-devsecops-verification-standard/blob/main/document/CODE-004-Static-Application-Security-Testing-SAST.md).
