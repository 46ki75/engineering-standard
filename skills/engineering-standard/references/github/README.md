# GitHub

- Follow GitHub flow: branch from the default branch, open a pull request, complete reviews and checks, merge, and delete the merged branch.
- Run the same applicable validators locally and in CI. Require pull requests and passing CI checks through rulesets or branch protection.

## GitHub Actions

### Dependency locking

- Use full release tags (for example, `actions/checkout@v7.0.1`) for actions covered by a [workflow dependency lockfile](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles). Keep full commit SHAs for reusable workflow calls (`jobs.<job_id>.uses`) and actions not covered by a lockfile.
- Install GitHub's extension with `gh extension install github/gh-actions-lock`. Run `gh actions-lock` from the repository root to onboard workflows and whenever you change their action dependencies. Commit the generated `.github/workflows/actions.lock` with the workflow changes; never edit it by hand. When migrating from SHA pins, verify that the locked commits match the old pins unless you're also updating the actions.
- Enable the `github-actions` ecosystem in `.github/dependabot.yml`. Dependabot updates the action version and its lockfile entry in the same PR for workflows already in the lockfile. It does not onboard new workflows.
- Review changed commits in the lockfile like any dependency update. Use `gh actions-lock --verify` for read-only verification; keep this networked check separate from offline `lint:actions`. Once all targeted workflows are onboarded, enable GitHub's [Require lockfile policy](https://docs.github.com/en/actions/how-tos/administer/enforce-workflow-lockfiles) where available.

### Validation

- Check workflow syntax and semantics with [jactionlint](https://github.com/jdx/jactionlint) using `--profile correctness`. Audit workflow security separately with [zizmor](https://docs.zizmor.sh/).
- Pin both tools through [mise](../mise/README.md). Put the commands in `lint:actions` and include it in the required `check` task. Run jactionlint with `--no-online` and zizmor with `--offline` so local and CI results do not depend on GitHub credentials. Pin optional linters such as ShellCheck and Pyflakes if enabled; otherwise explicitly disable them.
- When needed, put repository settings in [`.github/jactionlint.yaml`](https://jactionlint.jdx.dev/config) and [`.github/zizmor.yml`](https://docs.zizmor.sh/configuration/). Keep exceptions narrow and document why each is needed.
