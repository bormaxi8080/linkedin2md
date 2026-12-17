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

Back up local changes before switching versions. Copy any records you are authorized to retain to a separate private location. Starting with 0.3, the root input, output and backup folders are excluded from tracking. Historical commits may still contain personal data. Earlier permissions were specific to the demonstrations described in [RIGHTS.md](RIGHTS.md).
