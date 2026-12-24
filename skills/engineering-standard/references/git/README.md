# Contribution guides and Git

## Objective

Make contribution rules easy to find and communicate the impact of changes to reviewers and consumers.

## Applicability

Establishing project guidance, preparing commits, or configuring Git checks. Follow existing contribution guides, filenames, commit conventions, and branch policies.

## Acceptance criteria

- Humans and agents can find the shared rules before editing. More specific instructions explain local differences without duplicating or contradicting the shared rules.
- Commit messages describe the change. Breaking changes are recognizable and explain impact and migration.
- Automated checks enforce objective rules without claiming to assess the adequacy of an explanation.

## Verification

Follow the links from contributor and agent entry points. Check sample ordinary and breaking changes against the project's actual validator. If changing hooks, exercise real commits in a disposable repository and review the resulting messages.

## Implementation patterns

For a new repository, use `CONTRIBUTING.md` for shared rules and link to detailed references and tool configurations. In `README.md` and `AGENTS.md`, explicitly ask contributors and agents to read the guide before editing. Keep agent-only instructions in `AGENTS.md`.

## Reference implementation

For a project without a commit convention, prefer simplified Conventional Commits: `type[!]: summary`. Types are `feat`, `fix`, `chore`, `test`, `refactor`, and `docs`. For breaking changes, place `!` before `:`, leave a blank line, and explain impact and migration in the body. For example:

```text
feat!: replace the output flag

Scripts using --json must switch to --format json.
```

Use the project's [local validation](../quality/validation.md) mechanism for fast feedback. Reviewers decide whether the message accurately describes the change.
