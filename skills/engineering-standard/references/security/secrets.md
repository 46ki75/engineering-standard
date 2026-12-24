# Secret detection

## Objective

Prevent passwords, tokens, keys, and other credentials from entering source control or build output.

## Applicability

Changes to credential handling, secret scanning, [local hooks](../quality/validation.md), and CI. Secret detection is distinct from application code analysis.

## Acceptance criteria

- Scans cover the intended content, including configuration and non-source files. A staged-content check inspects the index, not merely the same filenames on disk.
- Findings reach the responsible contributor without exposing the secret in logs. Suppressions are narrow, explained, and reviewable.
- A failed or skipped scan is distinguishable from a completed scan with no findings. A bypassable local hook is not the sole enforcement of a required policy.

## Verification

Use a scanner's harmless test fixture in a disposable repository. Check a partially staged file whose on-disk contents differ, then a clean change. Inspect the check status and redacted diagnostics. Never use real credentials as test data.

## Implementation patterns

Pair fast local checks with repository or CI enforcement. For example, export selected Git index entries to a temporary tree for a filesystem scanner such as Trivy. Keep the scanner's temporary files out of published artifacts.

## References

[OWASP DSOVS: hardcoded secrets detection](https://github.com/OWASP/www-project-devsecops-verification-standard/blob/main/document/CODE-002-Hardcoded-Secrets-Detection.md).
