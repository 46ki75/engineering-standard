# API contracts and type safety

## Objective

Keep producers, consumers, and published contracts consistent as an interface evolves.

## Applicability

Changes to public APIs, RPC methods, serialized messages, generated types, or protocol versions. Retain the existing protocol and contract ownership model when they meet the project's needs.

## Acceptance criteria

- Operations, wire names, required versus nullable fields, results, and errors match the implementation. Typed consumers can rely on the agreed shapes. Static types do not replace runtime checks at untrusted boundaries.
- Generated artifacts are reproducible from authoritative inputs. Independently owned schemas are valid in isolation and composition does not silently overwrite names, routes, or security settings.
- Supported clients retain their documented behavior. Incompatible changes have an explicit versioning or migration decision.

## Verification

Compare the contract with registered operations and representative success and error responses. Exercise malformed inputs and a supported older client. When generation applies, regenerate from a clean state and type-check a real consumer. For finite variants, round-trip representative payloads and detect missing cases.

## Implementation patterns

- **OpenAPI:** Derive operations from the router or compare the method/path inventory with it. Validate each service before merging documents, reject collisions, then generate client types from the validated result.
- **GraphQL:** Validate consumer operations against the schema and check resolver behavior, nullability, and errors. Preserve existing schema-first or code-first conventions.
- **gRPC:** Keep existing field numbers stable, reserve removed numbers, and test compatibility with an older generated client.
- **JSON-RPC:** Check response ID correlation, error envelopes, and notifications. For streaming transports, test split messages and cancellation.

When consuming an external schema offline, pin and verify the source during an explicit update, retain its license, and build from the reviewed local input.
