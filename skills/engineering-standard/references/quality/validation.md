# Lint, type checks, and local hooks

## Objective

Catch defects early without modifying unrelated work or mistaking a skipped check for success.

## Applicability

Configuring or running lint, static type analysis, and Git hooks. Local hooks are optional unless the project requires them.

## Acceptance criteria

- Checks use the intended package configuration and dependencies. Syntax, style, and type checks cover their declared scopes; passing one does not imply the others ran.
- Shared configuration and dependency changes trigger validation of affected consumers. A targeted check cannot stand in for the [full gate](../development-environment/tasks.md) when its selection omits affected code.
- Required failures propagate. An unexpected empty selection is investigated or reported. Check-only jobs preserve source files and the index. Build outputs and caches may change.
- Hooks preserve unrelated edits and partial staging. They state whether they check selected paths, staged content, or the whole workspace. Required merge checks also run independently of local hooks.

## Verification

Exercise a root file, a nested file, an explicitly selected new file, and an excluded file. Confirm which jobs ran. In a disposable checkout, introduce a lint violation and a type error independently, then try a partially staged change and compare the index and worktree before and after the hook.

## Notable tools

**[Lefthook](../lefthook/README.md) (preferred for new Git hooks):** Share selectors between hooks and [formatting](../formatting/README.md) tasks. Existing native hooks, Husky, or other runners can enforce the same behavior. Use the project's own linters and type checker.
