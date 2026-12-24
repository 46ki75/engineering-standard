# Test and coverage reports

## Objective

Preserve evidence of which behaviors were tested, which failed, and what the coverage numbers represent.

## Applicability

Projects generating or consuming test results or coverage. Generating a report, uploading it to a service, and enforcing a threshold are separate decisions.

## Acceptance criteria

- Reports identify the suite and revision. Failures and skips remain visible. Collecting reports does not turn a failed test into a passing job.
- Coverage identifies its inputs and exclusions. Merging detects missing inputs and excludes stale output. Instrumentation or upload errors are distinct from test failures.
- Publishing does not give untrusted test code credentials. A skipped external upload does not erase available local results.

## Verification

Fail a test in a fixture and check both the nonzero outcome and retained results. Remove an expected coverage input and verify that the merge cannot silently publish partial totals. Compare the reported suite list with the actual test selection, including browser tests, doctests, and live tests where relevant.

## Implementation patterns

Export JUnit XML per suite and LCOV for coverage, with HTML for inspection. Derive multiple formats from one instrumented execution where possible. Collect available reports on failure and isolate authenticated uploads in a separate job.

Use an explicit case inventory for finite contracts such as schema variants. Check for missing cases and orphaned fixtures; line coverage cannot prove that every variant is exercised.
