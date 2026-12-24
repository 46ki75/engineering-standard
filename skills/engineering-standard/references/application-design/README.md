# Application boundaries and testability

## Objective

Make behavior testable without tying application policy to a particular framework or external system.

## Applicability

Changes to component boundaries, external I/O, state transitions, and failure recovery. Pure code does not need a dependency injection framework or a new abstraction solely for testing.

## Acceptance criteria

- The changed behavior can be exercised through its supported interface. Tests can control relevant external effects and failures without duplicating application logic.
- Public consumers do not need private implementation dependencies. Documented dependency boundaries hold for production code and examples.
- Remote work has appropriate limits on time, data, and retries. Cancellation releases owned resources. A request to stop is not evidence that cleanup completed.
- A rejected or uncertain write is not treated as a confirmed success. Retrying cannot duplicate a mutation or overwrite another writer's update.

## Verification

Run the same behavioral assertions against a controlled dependency and an applicable real local adapter. Exercise the relevant failures: a stalled response, repeated pagination cursor, interrupted write, concurrent update, or cancellation during startup. Check resulting state, resource cleanup, and whether another attempt was made.

## Implementation patterns

- Pass functions, values, traits, or interfaces at existing boundaries. A test-owned HTTP server can also provide control without changing production APIs.
- Inspect the dependency graph for forbidden edges. Compile an example using only the public facade and supported test helpers.
- Limit traversal separately from transport bytes and timeouts. Use idempotency guarantees or reconcile uncertain state before retrying a write.
