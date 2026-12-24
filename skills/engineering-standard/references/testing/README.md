# Test strategy and isolation

## Objective

Detect regressions at the least expensive layer that can reproduce the relevant behavior.

## Applicability

Behavior changes, regression tests, test infrastructure, and release QA. Choose scope and external access independently: a browser journey can be hermetic, while a single API call can be live.

## Acceptance criteria

- Tests exercise production behavior and assert observable results, including relevant failure paths. Ordinary tests need no live credentials, personal configuration, or external services.
- Each test owns its mutable resources. Parallel runs, execution order, and cleanup do not change outcomes. Asynchronous assertions wait for an observable condition with a bound, not an arbitrary delay.
- Live tests are separately selectable and limited to authorized test data. A deployed E2E result identifies the environment and revision tested. Skips and untested journeys remain visible.
- Visual snapshots have stable inputs and at least one semantic assertion. Updating expected output is an explicit review decision.

## Verification

Run focused tests, then the appropriate suite with live credentials absent. Exercise failure and cleanup, and repeat order-sensitive cases independently. For deployment automation, compare the deployed revision with the test checkout and reported status. Verify selection without invoking live services unless authorized.

## Implementation patterns

| Scope                       | Good fit                                                                                                        |
| --------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Unit                        | Pure logic, validation, state transitions, and deterministic clock or event inputs.                             |
| Hermetic integration        | Real cooperating components with temporary storage, fixtures, or test-owned loopback servers.                   |
| Live integration            | Provider-specific behavior that cannot be established locally. Use dedicated, least-privileged test accounts.   |
| Browser or native component | Native focus, layout, rendering, and platform APIs that a simulated environment cannot reproduce.               |
| End-to-end QA               | Critical user journeys through the assembled system. State which dependencies are real and which are simulated. |

For streaming features, replay controlled event sequences covering interruption, errors, and cancellation. For OS-specific code, combine portable policy tests with native checks. Keep performance measurements separate from ordinary [work-limit assertions](../performance/README.md).
