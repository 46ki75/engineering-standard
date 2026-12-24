# Environment variables

## Objective

Make configuration predictable without leaking credentials or relying on personal shell state.

## Applicability

Configuration inputs, child processes, setup scripts, tests, and CI jobs that read or forward environment variables.

## Acceptance criteria

- Required inputs, defaults, and precedence are explicit. Missing or invalid values fail before a dependent operation, with a diagnostic that does not reveal the value.
- Credentials are available only to the operations that need them. Ordinary tests do not depend on a personal environment file or inherited live credentials.
- Examples use synthetic values. Local overrides and secrets stay out of tracked files, logs, and artifacts.

## Verification

Run with a clean environment, then with conflicting synthetic inputs. Confirm precedence and missing-input handling. Use a harmless sentinel to check the environment seen by an ordinary child process and inspect captured output for leaks.

## Implementation patterns

Parse configuration at the application boundary and pass validated values to consumers. A CLI might give flags precedence over environment variables and then defaults. A task runner can unset inherited credentials for ordinary tests and load a redacted environment file only for a separate live task.
