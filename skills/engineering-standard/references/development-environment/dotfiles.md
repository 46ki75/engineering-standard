# Personal dotfiles

## Objective

Reproduce personal configuration without overwriting unrelated files or making a project depend on one developer's machine.

## Applicability

Managing a user's dotfiles or workstation bootstrap, not setting up an ordinary project checkout.

## Acceptance criteria

- Managed sources and destinations are explicit for each supported platform. Generated state and unrelated local files remain unmanaged.
- Changes can be previewed. Conflicting files are preserved until reconciled, and repeated deployment leaves correct destinations unchanged.

## Verification

Bootstrap twice in a disposable home. Check link targets or file contents, not just existence. Compare the second run with the first, including timestamps, and check that an unrelated file survives. Exercise platform-specific destinations on their respective hosts.

## Notable tools

**[mise dotfiles](https://mise.jdx.dev/dotfiles.html) (preferred):** Use `[dotfiles]` mappings and target variants. For directories containing generated state, `mode = "symlink-each"` with `manifest = "git"` selects individual tracked files. Stage intended additions before previewing.

## Reference implementation

From a reviewed, trusted dotfiles checkout, preview with `mise dot apply --dry-run --verbose`. Reconcile conflicts rather than forcing replacement. When deployment is requested, use `mise dot apply`, then `mise dot status --missing` and verify the destinations. The checkout must remain available for symlinked files.
