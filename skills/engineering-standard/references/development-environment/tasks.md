# Task execution

## Objective

Make the project's checks discoverable, repeatable, and consistent between local development and CI.

## Applicability

Changes to task runners, package scripts, build graphs, or CI checks. A project may use one aggregate command or a documented set of jobs.

## Acceptance criteria

- Contributors can identify the full set of required checks and what a faster subset omits. Local and CI entry points share the underlying definitions where feasible.
- Each consumer declares its prerequisites, including generated inputs. The full check covers every intended package and propagates failures from required steps.
- Checks preserve source files and expose useful diagnostics. Publishing, deployment, live tests, and other consequential operations are distinct from ordinary validation.

## Verification

Trace commands to their actual jobs rather than inferring behavior from names. Run a consumer from a clean build state. In a disposable fixture, make one required step fail and confirm that the overall check fails too. For migrations, compare argument forwarding, working directories, environment, output paths, and side effects before and after.

## Notable tools

- **[mise](../mise/README.md#task-contracts) (preferred for a new runner):** Use `lint`, `fmt`, `fmt-check`, `test`, and `check` as applicable. An optional `check:quick` targets roughly ten seconds, not a hard cutoff. Prefer package-owned tasks and a root dependency graph in monorepos.
- **Just, Make, package scripts, or native build systems:** Keep existing entry points when they provide equivalent checks. For example, `just ci` can be the full gate while `just check` only compiles.

## Reference implementation

For the mise convention, document routine local checks as `mise run --silent <task>` and CI checks as `mise run <task>`. Rerun failed read-only checks without `--silent` for full diagnostics. Do not replay a side-effecting task just to recover logs.
