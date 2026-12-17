# How the vault is built

1. Discover matching files by stem in one input directory. Check profile names and JSON sections before importing.
2. When backups are enabled, save source JSON in a SHA-256 directory under the private backup root. Full mode also saves included attachments when backups are enabled. Restricted modes skip backups by default. Matching content and filenames reuse the same verified backup.
3. Prepare the current profile in a temporary directory. Generate normalized JSON and Markdown. Render a PDF when requested. Replace generated files individually and leave the original input in place.
4. Create a summary with a stable identifier and a separate `notes.md`. Existing summaries are preserved unless `--regenerate` is requested. Regeneration requires backups. Before replacing a summary the converter saves a backup and reuses its profile ID.
5. Scan the output records and atomically replace `profiles.md` with links to existing files.

The import is incremental. Use one writer at a time. A failure may leave already converted profiles in place. Removed source files, prior attachments and PDFs are not automatically pruned. For a clean snapshot use a new output directory. Renaming a stem creates a separate profile. Keep independent backups of manual notes.
