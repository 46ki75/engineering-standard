# Project-specific formatting

## Objective

Make formatting repeatable and ensure the read-only check verifies exactly what the formatter writes.

## Applicability

Formatting covered files or changing selectors, formatter configuration, editor integrations, or hooks. Honor the project's existing policy, including deliberate exclusions and wider workspace scope.

## Acceptance criteria

- Write and check modes use the same roots, patterns, exclusions, tool versions, and configuration discovery. Checking never modifies source files. Repeated formatting is stable.
- Formatting preserves excluded files, unrelated edits, and partial staging. Empty selections are distinguishable from successful checks. Formatting does not install tools or update locks.
- Configured editor integrations produce the same result as the project formatter for equivalent input.

## Verification

Save buffers before disk checks. Format affected, covered files and verify the same selection. Report failures and unexpected empty selections. When changing integration, try deliberately unformatted input: the check fails without writing, formatting changes it once, a second format is stable, and the check passes. Verify actual editor saves separately; CLI checks cannot establish buffer behavior.

## Reference implementation

For a new integration, [mise tasks](../mise/README.md) can delegate selection to [Lefthook](../lefthook/README.md). Keep rules in the native formatter configuration. The following command pairs use the example's task names and file placeholders:

| Tool          | `fmt`                                           | `fmt-check`                                             |
| ------------- | ----------------------------------------------- | ------------------------------------------------------- |
| Prettier      | `pnpm exec prettier --write {files}`            | `pnpm exec prettier --check {files}`                    |
| Ruff          | `uv run --locked --no-sync ruff format {files}` | `uv run --locked --no-sync ruff format --check {files}` |
| Cargo/rustfmt | `cargo fmt --all`                               | `cargo fmt --all -- --check`                            |
| Terraform     | `terraform fmt {files}`                         | `terraform fmt -check {files}`                          |

These are command patterns, not a universal tool list. Use the repository's package manager and supported CLI versions. Terraform's provider lockfile does not pin the Terraform CLI.

### Scope and project context

`cargo fmt --all` uses Cargo metadata, including each crate's edition, but formats the whole workspace even when one Rust file triggered the job. Document that wider scope and verify it is acceptable before running it in a dirty worktree. Do not replace it with a hardcoded edition unless that is the project's explicit policy.

Working directories affect executable resolution and ignore-file discovery. For example, run web-package Prettier jobs from that package's root. Mirror necessary exclusions in Lefthook when a tool's explicit-file interface bypasses its normal discovery or ignore rules.

If a project deliberately uses a linter's fixer as its formatting policy, document the overlap. For example, `markdownlint-cli2 --fix` can leave unfixable lint errors, and the read-only `markdownlint-cli2` command can serve both `lint` and `fmt-check`. Do not silently substitute a different Markdown formatter.

### Editors and agent hooks

Select one formatting owner per language and match the CLI version, configuration, and ignore context.

Lefthook operates on filesystem paths; it is not an LSP server or a stdin-to-stdout editor formatter. Use the editor's native formatter integration for buffer formatting. An agent's after-write hook can run `mise run --silent fmt --file <repo-relative-path>`, followed by `fmt-check` and `lint` tasks on the same scope. Normalize absolute paths before passing them to repository-relative globs.

A nonblocking save hook that suppresses formatting failures still requires explicit validation before completion. Batch changed files into one call per hook. Use the full `check` gate for changes to shared configuration or manifests that can affect otherwise untouched files.

## Earlier evaluation

The [historical dprint reference](dprint.md), [example](dprint.example.json), and [evaluation](../../../../evals/formatting/README.md) retain the evidence for the earlier dprint-based workflow. They do not establish a requirement to adopt or replace dprint.
