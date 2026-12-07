# GitHub

- Follow GitHub flow: branch from the default branch, open a pull request, complete reviews and checks, merge, and delete the merged branch.
- Run the same applicable validators locally and in CI. Require pull requests and passing CI checks through rulesets or branch protection.

## GitHub Actions

- Check workflow syntax and semantics with [actionlint](https://github.com/rhysd/actionlint) and audit workflow security with [zizmor](https://docs.zizmor.sh/).
- Pin both tools through [mise](../mise/README.md). Put the commands in `lint:actions` and include it in the required `check` task. Run zizmor offline so local and CI results do not depend on GitHub credentials. Pin any optional actionlint integrations you enable, or disable them explicitly so checks do not depend on what's on `PATH`.
- Start with the tool defaults. When needed, put repository settings in [`.github/actionlint.yaml`](https://github.com/rhysd/actionlint/blob/main/docs/config.md) and [`.github/zizmor.yml`](https://docs.zizmor.sh/configuration/). Keep exceptions narrow and document why each is needed.
