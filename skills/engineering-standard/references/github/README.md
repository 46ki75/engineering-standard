# GitHub collaboration and automation

## Objective

Keep changes reviewable and prevent automation from silently changing dependencies or granting unrelated privileges.

## Applicability

GitHub repositories, pull request policies, and GitHub Actions workflows. Do not migrate a different hosting or CI platform to use this example.

## Acceptance criteria

- The project's required review and validation apply to the intended revision. CI runs the applicable [project checks](../development-environment/tasks.md) and propagates failures.
- External workflow dependencies resolve to reviewed immutable revisions. Updates are deliberate and reviewable.
- Workflow correctness and security are checked separately from application code. Untrusted changes cannot obtain publishing credentials. Jobs have only the permissions they need.

## Verification

Trace triggers, path filters, job dependencies, and permissions for pushes and pull requests, including forks. Compare required checks with the actual job set. Inspect dependency resolutions, not only version labels. Verify hosted rules and results when available; local YAML alone cannot establish branch protection.

## Implementation patterns

For new GitHub projects, prefer short-lived branches from the default branch, pull requests, completed reviews and checks, then merging and deleting the branch. Use rulesets or branch protection for required checks. Separate unprivileged builds from authenticated uploads and [release jobs](../delivery/README.md).

## Reference implementation

### GitHub Actions

The following is one approach for new workflows. Existing full commit pins satisfy the immutability criterion without a lockfile migration.

#### Dependency locking

- Use full release tags (for example, `actions/checkout@v7.0.1`) for actions covered by a [workflow dependency lockfile](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles). Keep full commit SHAs for reusable workflow calls (`jobs.<job_id>.uses`) and actions not covered by a lockfile.
- Install GitHub's extension with `gh extension install github/gh-actions-lock`. Run `gh actions-lock` from the repository root to onboard workflows and whenever you change their action dependencies. Commit the generated `.github/workflows/actions.lock` with the workflow changes; never edit it by hand. When migrating from SHA pins, verify that the locked commits match the old pins unless you're also updating the actions.
- Enable the `github-actions` ecosystem in `.github/dependabot.yml`. Dependabot updates the action version and its lockfile entry in the same PR for workflows already in the lockfile. It does not onboard new workflows.
- Review changed commits in the lockfile like any dependency update. Use `gh actions-lock --verify` for read-only verification; keep this networked check separate from offline `lint:actions`. Once all targeted workflows are onboarded, enable GitHub's [Require lockfile policy](https://docs.github.com/en/actions/how-tos/administer/enforce-workflow-lockfiles) where available.

#### Validation

- Check workflow syntax and semantics with [jactionlint](https://github.com/jdx/jactionlint) using `--profile correctness`. Audit workflow security separately with [zizmor](https://docs.zizmor.sh/).
- In the [mise example](../mise/README.md), pin both tools and include `lint:actions` in `check`. Use `--no-online` for jactionlint and `--offline` for zizmor so local and CI results do not depend on GitHub credentials. Pin optional linters such as ShellCheck and Pyflakes if enabled; otherwise explicitly disable them.
- When needed, put repository settings in [`.github/jactionlint.yaml`](https://jactionlint.jdx.dev/config) and [`.github/zizmor.yml`](https://docs.zizmor.sh/configuration/). Keep exceptions narrow and document why each is needed.
