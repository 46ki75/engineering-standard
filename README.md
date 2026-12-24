# Engineering standard

Start with [SKILL.md](skills/engineering-standard/SKILL.md) and read the [topics](skills/engineering-standard/SKILL.md#topics) relevant to the change. Each topic defines when it applies, acceptance criteria, and ways to verify them. Tools and implementation patterns are examples. Keep a working approach that meets the criteria; address gaps in place before considering migration.

The [cross-project review](evals/conventions/README.md) records examples from eight projects. The commands below are specific to maintaining this repository.

## Setup

Install [mise](https://mise.jdx.dev/installing-mise.html) 2026.9.9 or newer. From the repository root, install the tools locked by `mise.toml` and `mise.lock`, then initialize project dependencies and the Git hook:

```sh
mise trust mise.toml
mise install github:jdx/jactionlint node pnpm python uv zizmor
mise run --silent setup
```

Project-scoped strict locking is enabled in `mise.toml`; explicit tool names keep installation focused on this repository. The lockfile includes macOS arm64 and Linux x64 artifacts. uv manages `.venv` and the pinned Ruff development dependency, using mise's Python through `UV_PYTHON`.

Shell activation is optional. Make `mise` available on PATH for terminal, editor, and Git-hook processes. Tasks and hooks use prepared tools and dependencies. Rerun both setup commands after toolchain changes, or just `mise run --silent setup` after dependency changes. `mise tasks ls` lists available tasks.

## Formatting and validation

`mise.toml` defines the task graph; `lefthook.yml` supplies file selection and commands for the file-scoped checks:

| Command                          | Purpose                                                                                                                                           |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `mise run --silent lint`         | Ruff lint checks for Python                                                                                                                       |
| `mise run --silent lint:actions` | Offline workflow correctness with jactionlint and security audits with zizmor                                                                     |
| `mise run --silent fmt`          | Ruff formatting for Python; Prettier for TypeScript, JavaScript, Markdown, JSON, and YAML                                                         |
| `mise run --silent fmt-check`    | Read-only verification of the same formatting scope                                                                                               |
| `mise run --silent check`        | Lint, formatting, TypeScript type checking, offline Node/Python tests, Python lockfile consistency, and retained formatting-evidence verification |

`lint`, `fmt`, and `fmt-check` select tracked files by default. Pass repeated `--file <repo-relative-path>` arguments to select specific files, including new untracked files:

```sh
mise run --silent fmt --file scripts/validate-commit-message.ts --file README.md
mise run --silent fmt-check --file scripts/validate-commit-message.ts --file README.md
mise run --silent lint --file evals/lefthook/verify.py
```

Paths are repository-root-relative, even from a subdirectory. `check` is project-wide: its file-scoped lint and formatting tasks use `--all-files`. Frozen evaluation inputs, results, and the hash-verified dprint example are excluded from formatting. The live `internal`-repository evaluation is a separate, explicit operation documented in [evals/lefthook](evals/lefthook/README.md).

`check` also runs `lint:actions` on all `.yml` and `.yaml` files in `.github/workflows/`, including untracked files, and reports a skip if there are none. See the [GitHub Actions example](skills/engineering-standard/references/github/README.md#github-actions).

Local commands use `--silent`, which hides successful output and child diagnostics on failure. Rerun a failed task without `--silent` to expose its diagnostics. To suppress mise's command announcements while retaining child diagnostics, or to request detailed native-tool output:

```sh
LEFTHOOK_OUTPUT=false mise run --quiet --output interleave check
LEFTHOOK_OUTPUT=summary,success,failure,skips,execution_out mise run check
```

The individual test commands are also available:

```sh
mise run --silent typecheck
mise run --silent test
mise run --silent test:node
mise run --silent test:python
mise run --silent test:calibration
```

CI should install the locked tools and dependencies and run `mise run check` using the same configuration. See the [task execution criteria](skills/engineering-standard/references/development-environment/tasks.md), [mise implementation](skills/engineering-standard/references/mise/README.md), and [migration results](evals/mise/README.md).

## Local commit-message validation

The `commit-msg` hook checks the [commit-message format](skills/engineering-standard/references/git/README.md#reference-implementation), including a blank line before the body and a non-comment body for breaking changes. Git's editor comments and appended diffs do not count as a body. The hook prints an error and aborts the commit when validation fails. Review determines whether the type is appropriate and the impact and migration explanation is adequate.

The validator and tests are written in TypeScript and executed with `tsx`. Type checking runs separately through `tsc --noEmit`. The tests use Node's built-in test runner and create commits in disposable copies of this repository to verify acceptance, rejection, amendments, and the `--no-verify` bypass. The validator can also be invoked as `mise run validate:commit <message-file>` in CI.
