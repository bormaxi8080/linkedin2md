# Release process

[VERSION](VERSION) contains the current semantic version without a prefix. The public interface is the command line, its exit status and the documented file layout. Before 1.0, increment the minor version for features and breaking changes and document migration steps. Use patch releases for compatible fixes, documentation and maintenance.

1. Work from an up-to-date main. Check that no personal records or local configuration are staged.
2. Update VERSION and add a dated entry at the top of CHANGELOG.md. Include any migration instructions.
3. Run the documented checks, inspect the staged diff and commit the release.
4. Create an annotated tag named vX.Y.Z on that commit and push main and the tag atomically. Verify the remote commit and peeled tag match. Never move a published tag.
