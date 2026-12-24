# Reproducible toolchains

## Objective

Make builds and checks reproducible without relying on a contributor's personal setup.

## Applicability

Bootstrap, development tools, runtimes, dependency resolution, and CI or container provisioning. Distinguish the development toolchain from the range of versions supported for consumers.

## Acceptance criteria

- Contributors and CI can reproduce the intended tool releases on supported hosts. Each version has one authoritative declaration or resolution, including the patch release where it affects reproducibility.
- Provisioning is explicit. Ordinary validation uses prepared dependencies and does not silently install tools, update locks, or change source files.
- Changes to versions and resolved dependencies are reviewable. Generated integrity data retains its original bytes.

## Verification

Use a clean checkout or isolated environment. Check actual executable paths and versions, including in noninteractive shells. After setup, run validation and inspect the diff. In a disposable copy, confirm a stale lock produces a visible failure rather than an implicit update.

## Notable tools

- **[mise](../mise/README.md) (preferred for new shared toolchains):** Pin exact releases, commit the lock and its sidecars, and disable automatic installation during checks.
- **Ecosystem tools:** A native toolchain file, package manager lock, or pinned build image can already provide the necessary controls. For Rust, prefer rustup with `rust-toolchain.toml`. Avoid declaring the same pin in two places.
