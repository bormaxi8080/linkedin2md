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

Start with a fresh output directory for each mode. The source is never deleted. Existing backups and exports from older versions are unaffected.

- Full mode copies supplied records and attachments. Use `--no-attachments` to omit supplied sidecars. `--no-backup` disables the extra backup copy, leaving identifiable data in the output.
- `--no-contacts` strips common structured contact fields and skips attachments. Names, filenames, free text and custom fields can still identify individuals.
- `--redact` writes only a random alias and section counts for each record. Repeating a run requires a fresh empty output unless a stable key was used.
- `--strict-privacy` combines random aliases with counts only, no backups and no conversion logs. It rejects stable keys and explicit backups.
- `--no-logs` suppresses normal conversion output and file-specific diagnostics. The shell, operating system and other tools may keep independent records.

Restricted exports skip backups by default from v0.8.0. Explicit `--with-backup` retains the original JSON, including sensitive fields. Summary regeneration requires backups. Use `--dry-run` to check inputs without writing. Review exports before sharing. Counts and external context can still identify people.

## Repeatable pseudonyms

For longitudinal work with `--redact`, supply `--alias-key /private/path/to/key`. Use a file containing 32 cryptographically random bytes outside the repository and all data folders, readable only by its owner (0600 on Unix). Keep each study’s key separate. Never publish it. HMAC-SHA256 derives a 128-bit alias from that secret and the filename stem. A fingerprint in the vault detects key changes. A new key needs a fresh vault. A leaked key can enable guessing filenames.

## Backup retention

Backups are not encrypted by the converter. Use local encrypted storage and restrict directory access to the current user. `--backup-dir` and `--backup` are equivalent. To preview files older than 30 days in a dedicated backup folder, run

```bash
./linkedin2md prune-backups --backup-dir workspace/backup --backup-retention-days 30
```

Only add `--apply` after reviewing the count. This permanently deletes qualifying regular files whose content matches the SHA-256 folder name. Age is based on the file modification time, even when an identical backup was reused recently. This does not purge original inputs, exports, the vault, snapshots or synchronized copies.
