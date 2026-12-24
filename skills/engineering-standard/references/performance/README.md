# Performance and regression testing

## Objective

Detect meaningful regressions without treating noisy timing measurements as deterministic tests.

## Applicability

Changes affecting an agreed performance budget, a measured bottleneck, or a performance-sensitive path. Use browser measurements only for relevant web experiences.

## Acceptance criteria

- A performance claim names the workload, metric, comparison baseline, and relevant environment. Report variability and limitations alongside the result.
- A regression gate uses a repeatable measurement or a deterministic limit on work. Thresholds reflect project requirements, not a tool's generic score.

## Verification

Run the same representative workload before and after the change under comparable conditions. Check that equivalent output is produced. For a web page, keep the route, data, device profile, and cache conditions consistent. Repeat measurements before attributing a change to the implementation.

## Implementation patterns

Assert stable properties such as the number of database calls, rows touched, or cells repainted in ordinary tests. Keep timing baselines and their revisions separately. A benchmark smoke test proves the benchmark runs, not that performance improved.

## Notable tools

- **Lighthouse:** Repeatable lab audits of web pages. Inspect relevant metrics rather than relying only on an aggregate score.
- **Criterion:** Statistical benchmarks for Rust workloads.
