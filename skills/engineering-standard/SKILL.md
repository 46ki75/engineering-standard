---
name: engineering-standard
description: Apply outcome-based engineering standards when implementing, reviewing, or documenting software. Evaluate existing tools and architecture against acceptance criteria for development environments, security, quality, testing, APIs, application design, performance, delivery, Rust, and collaboration.
---

## How to apply this skill

1. Before editing, read the project's contribution guide and applicable local instructions, including guides under other names or in subdirectories. Project rules take precedence over this skill's defaults. Clarify conflicts that would change the requested behavior.
2. Inspect the existing implementation, tests, and actual local and CI entry points. Read only the topics relevant to the requested work. Use **Applicability** to determine scope and **Acceptance criteria** to judge outcomes. **Verification** suggests ways to gather evidence; equivalent checks count.
3. Preserve tools, architecture, conventions, and public interfaces that meet the criteria. For a confirmed gap, extend the existing approach with the smallest change that closes it. If it cannot meet the need, explain why and propose a replacement before migrating, unless migration was requested. Do not fix unrelated gaps as part of the task.
4. **Notable tools**, **Implementation patterns**, and **Reference implementation** sections and their linked guides are examples, not requirements or approved lists. Consult them after assessing the project. Prefer designated options for a new capability when the project has no suitable approach. A tool's presence does not prove compliance; its absence is not a defect.
5. Run the project's applicable checks. When editing, format affected files covered by project policy and verify the same selection. Confirm the expected checks actually ran. Report failures, unexpected skips, and material verification limits. Distinguish missing evidence from a failed criterion and an agreed deferral from a pass.

## Engineering principles

- Add comments when they preserve information that would be costly to rediscover, such as rationale, constraints, invariants, or externally verified behavior; do not restate the code.
- Prefer direct, deterministic computation, execution, and verification over inference. Use calculators, tests, diagnostics, type checkers, linters, LSP diagnostics, direct execution, measurements, or other reproducible checks when applicable.
- Verify a problem before attempting to fix it, and verify the fix afterward using the same or an equivalent check whenever possible.
- When reproducing a bug, encode the reproduction as an automated test whenever practical. Confirm that the test fails before the fix, retain it as a regression test, and confirm that it passes afterward.
- When direct verification is not possible, rely on authoritative primary sources such as official documentation, specifications, and RFCs. Use secondary sources only for discovery or context, and verify their claims against primary sources whenever available.
- When iterative subagent review is requested, use a fresh reviewer each round. Verify findings before acting, fix confirmed defects, and add regression tests where practical. Explain rejected findings with evidence. Repeat until no actionable findings remain or the agreed review budget is exhausted; report unresolved findings and verification limits.
- Scale upfront planning to reversibility. For large or uncertain changes, settle decisions that are costly to reverse, such as public interfaces, data formats, migration and rollback paths, and invariants, and keep the rest of the plan high-level.
- For such changes, first extend the repository's existing validation to cover behavior that must be preserved and the intended invariants, record a baseline, including any pre-existing failures, and state what the checks do not cover. Proceed in small steps that each end without new failures, updating checks in the same step only for intended behavior changes. Revise the plan at checkpoints based on what you learn.

## Natural-language content

- Keep responses and other writing concise, and use American English.
- Draft long-form natural-language content in the existing source file or, when none exists, a temporary file. Publish or submit only the reviewed version, directly from the file when supported.
- After creating or updating documentation, instructions, prompts, or other prose, review the affected document or message as a whole before finalizing it. Identify and fix unnecessary repetition and inconsistencies, including conflicts with documents it links to or depends on. Confirm that retained repetition serves a purpose. Address organization before sentence-level wording, and preserve necessary context and technical meaning.

## Topics

- Development environment: [toolchains](references/development-environment/toolchains.md), [task execution](references/development-environment/tasks.md), [environment variables](references/development-environment/environment.md), [dotfiles](references/development-environment/dotfiles.md).
- Security: [dependencies and licenses](references/security/dependencies.md), [secret detection](references/security/secrets.md), [static analysis](references/security/sast.md), [dynamic testing](references/security/dast.md).
- Code quality: [formatting and editors](references/formatting/README.md), [lint, type checks, and Git hooks](references/quality/validation.md), [Rust](references/rust/README.md).
- Testing: [test strategy and isolation](references/testing/README.md), [test and coverage reports](references/testing/reports.md).
- Design: [API contracts](references/api-contracts/README.md), [application boundaries and testability](references/application-design/README.md), [logging and health](references/application-design/observability.md), [performance](references/performance/README.md).
- Collaboration and delivery: [contribution guides and Git](references/git/README.md), [GitHub and Actions](references/github/README.md), [packaging and releases](references/delivery/README.md).
