# Release process

[VERSION](VERSION) contains the current semantic version without a prefix. The public interface is the command line, its exit status and the documented file layout. Before 1.0, increment the minor version for features and breaking changes and document migration steps. Use patch releases for compatible fixes, documentation and maintenance.

1. Work from an up-to-date main. Check that no personal records or local configuration are staged.
2. Update VERSION and add a dated entry at the top of CHANGELOG.md. Include any migration instructions.
3. Run the documented checks, inspect the staged diff and commit the release.
4. Create an annotated tag named vX.Y.Z on that commit and push main and the tag atomically. Verify the remote commit and peeled tag match. Never move a published tag.

## One-time privacy exception, 2026-12-17

The maintainer authorized a history cleanup for v0.7.1. We regenerated the annotated tags v0.1.0 through v0.7.0 on the cleaned commits to remove historical demonstration records. Version numbers remain unchanged. Commit IDs and archive checksums can differ from copies obtained before the cleanup. The normal rule against moving tags continues to apply.

Clone a fresh copy before contributing. Preserve any independent local work privately and review it before applying it to the new history. Do not merge or push the old history back.
