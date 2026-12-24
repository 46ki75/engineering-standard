# Packaging, releases, and deployment

## Objective

Deliver the reviewed change to the intended target and preserve a safe recovery path.

## Applicability

Distribution builds, publication, infrastructure changes, deployments, and rollback. Apply only the stages the project uses. Reviewing or validating a release does not authorize publishing or changing a live system.

## Acceptance criteria

- The tested revision, version, artifact, and intended target agree. The distribution includes required runtime files, licenses, and notices, without local secrets, stale builds, or undeclared workspace dependencies.
- A rehearsal cannot publish. Privileged steps use narrowly scoped access and cannot promote unreviewed inputs. A change to the reviewed plan, revision, or target invalidates approval.
- Where traffic is switched, a failed candidate check leaves the serving version intact. Recovery uses a known compatible version or a documented alternative for irreversible changes.

## Verification

Build and inspect the actual package. Try its public entry points from a clean consumer outside the workspace. Test a mismatched tag and unintended file in a disposable fixture. Use simulated deployment clients to exercise plan drift, failed promotion, and rollback without touching production.

## Implementation patterns

- Build from an allowlist of runtime files. Smoke-test the extracted binary or load the built package in fresh processes for each supported module format.
- Separate packaging from signing and publication. Promote the tested artifact instead of rebuilding it with different inputs.
- Compare planned resource and output changes with the approved revision and environment before applying. Keep sensitive values out of summaries. Record the previous serving version before switching traffic and retest any rollback candidate.
