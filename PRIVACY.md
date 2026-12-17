# Working with personal documents

Process only files you have permission to use. Keep personal data in a private directory outside the checkout or in the ignored workspace. Git ignore rules do not encrypt data, remove tracked history or prevent forced staging. Inspect the staged diff before publishing anything.

| Directory | Purpose |
| --- | --- |
| workspace/input | Authorized local files |
| workspace/output | Generated notes and copies of supplied records |
| workspace/backup | Private backup copies |
| examples | Public, fictional fixtures only |

Keep your vault out of shared sync folders unless everyone with access is authorized. Review retention periods for input, generated files, notes, logs, sync and backups. Respect deletion requests across those copies. Do not paste personal data in issues or pull requests.

## Migrating from 0.2

Back up local changes before switching versions. Copy any records you are authorized to retain to a separate private location. Starting with 0.3, the root input, output and backup folders are excluded from tracking. The v0.7.1 cleanup removed legacy records from the published branch and tags. Earlier clones, forks, caches and downloaded archives may still contain personal data. See [the migration notice](VERSIONING.md). Earlier permissions were specific to the demonstrations described in [RIGHTS.md](RIGHTS.md).

## Conversion modes

Use a separate empty output directory for each mode. The default copies supplied records and attachments. `--no-contacts` removes common structured contact fields and skips attachments. Names, filenames, free text and custom fields can still identify people. `--redact` writes deterministic pseudonyms and section counts only. Pseudonyms derived from filenames can be guessed. Review any export before sharing.

All modes keep the original JSON in a private, content-addressed backup. Existing notes and earlier output are never sanitized by switching modes. Use a fresh directory for a new export. `--dry-run` validates input structure without creating files.
