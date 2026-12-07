# GitHub

- Follow GitHub flow: branch from the default branch, open a pull request, complete reviews and checks, merge, and delete the merged branch.
- Run the same applicable validators locally and in CI. Require pull requests and passing CI checks through rulesets or branch protection.

## GitHub Actions

- Check workflow syntax and semantics with [jactionlint](https://github.com/jdx/jactionlint) using `--profile correctness`. Audit workflow security separately with [zizmor](https://docs.zizmor.sh/).
- Pin both tools through [mise](../mise/README.md). Put the commands in `lint:actions` and include it in the required `check` task. Run jactionlint with `--no-online` and zizmor with `--offline` so local and CI results do not depend on GitHub credentials. Pin optional linters such as ShellCheck and Pyflakes if enabled; otherwise explicitly disable them.
- When needed, put repository settings in [`.github/jactionlint.yaml`](https://jactionlint.jdx.dev/config) and [`.github/zizmor.yml`](https://docs.zizmor.sh/configuration/). Keep exceptions narrow and document why each is needed.
