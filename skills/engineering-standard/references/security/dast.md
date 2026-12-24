# Dynamic application security testing (DAST)

## Objective

Decide whether security testing of a running application justifies its cost and operational risk.

## Applicability

When planning assurance for a deployed application or service. A library with no running target may be out of scope. Follow mandatory project or regulatory requirements before considering deferral.

## Acceptance criteria

- The decision accounts for exposure, sensitive data, likely impact, environment costs, and the effort to review results.
- Where policy permits deferral, record the reason, remaining risk, and a review trigger such as the first public release. Deferral is not a passing test.
- When adopted, testing has an authorized scope, a controlled environment, and a process for reviewing results. Functional end-to-end tests alone do not count as DAST.

## Verification

Review the decision and any current evidence for the relevant deployment. Check that the target, revision, scope, and limitations are identifiable. Report missing evidence separately from a deliberate deferral. A request to review configuration does not authorize testing a running service.

## References

[OWASP DSOVS: dynamic application security testing](https://github.com/OWASP/www-project-devsecops-verification-standard/blob/main/document/TEST-002-Dynamic-Application-Security-Testing-DAST.md).
