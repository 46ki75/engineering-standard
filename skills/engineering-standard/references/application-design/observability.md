# Logging and service health

## Objective

Expose useful operational signals without disclosing private data or interfering with application output.

## Applicability

Request logging, diagnostics, command-line output, and service health endpoints. Apply probe criteria only to services that expose or need them.

## Acceptance criteria

- Logging can be captured or redirected without changing business behavior. Enabling diagnostics does not corrupt machine-readable results or protocol traffic.
- Request summaries have a consistent completion point, severity, duration, and outcome. Fields omit credentials, private inputs, and raw upstream errors, including on unmatched routes.
- Liveness reports process health. Readiness reflects whether the service can handle traffic without disclosing dependency details.

## Verification

Capture output for success, a missing route, and a failing dependency. Place harmless sentinels in headers, paths, queries, bodies, and error messages; confirm they do not appear. Compare CLI stdout with tracing on and off. Simulate a dependency outage and verify that readiness can fail while liveness remains healthy.

## Implementation patterns

Use the existing logger, framework middleware, or an injected output sink. Log the matched route template rather than a raw URL and omit it when unmatched. Structured records can include a stable error category and status without embedding an exception. Reserve stdout for data when it carries a protocol.
