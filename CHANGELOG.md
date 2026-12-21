# Changelog

Versions follow [Semantic Versioning](https://semver.org/). During 0.x, minor versions can introduce migration steps. See [VERSIONING.md](VERSIONING.md).

## [0.12.7](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.7) - 2026-12-21

- Generate a reviewable PDF wheel and inventory patch for Dependabot PRs with drift. Keep license review and publication checks mandatory.

## [0.12.6](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.6) - 2026-12-21

- Update fpdf2 to 2.9.0 (LGPL-3.0-only), refresh its wheel hash and the PDF inventory.

## [0.12.5](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.5) - 2026-12-21

- Update fonttools to 4.69.1 (MIT), refresh wheel hashes and the PDF inventory.

## [0.12.4](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.4) - 2026-12-21

- Update actions/checkout to 7.0.1 for conversion checks, CodeQL and Pages.

## [0.12.3](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.3) - 2026-12-21

- Update actions/setup-python to 7.1.0 in conversion checks.

## [0.12.2](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.2) - 2026-12-21

- Recognize the exact Dependabot sign-off in commit messages while still scanning files and all other message content.

## [0.12.1](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.1) - 2026-12-21

- Add the local OSINTech support button to the guide and both READMEs. Check the button before publishing.

## [0.12.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.12.0) - 2026-12-19

- Offer minimal and OSINTech PDF themes. Existing commands keep the original PDF style without migration.

## [0.11.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.11.0) - 2026-12-19

- Add bilingual offline-first quick start and a scoped Pages deployment. No CLI migration required.

## [0.10.1](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.10.1) - 2026-12-17

- Check license notices, media and dependency files in CI. See the [rights review procedure](.github/RIGHTS_REVIEW.md).

## [0.10.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.10.0) - 2026-12-17

- Add a promotional banner featuring Diana with separate permission for its use. Limit the publication exception to the reviewed file paths and SHA-256 digests.
- Refresh both README guides with a first-name-only portrait credit and a walkthrough from fictional JSON to Markdown and PDF. Use the banner for the GitHub social preview.

## [0.9.1](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.9.1) - 2026-12-17

- Document the transition to checked pull requests and immutable release tags after this release. Tag the merged commit instead of pushing main directly.
- Add a private reporting link and a checklist for repository security settings.

## [0.9.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.9.0) - 2026-12-17

- Require Python 3.11+ for optional PDF installation and upgrade Pillow to 13.0.0. Markdown remains compatible with 3.10. Recreate the PDF environment on a supported interpreter.
- Pin wheel hashes, publish a CycloneDX inventory and check PyPI advisories. Schedule dependency updates and CodeQL analysis.
- Check staged and outgoing data with opt-in Git hooks and scan commits in CI. See CONTRIBUTING.md for setup.

## [0.8.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.8.0) - 2026-12-17

- Restricted modes now skip source backups by default. Use --with-backup to opt in. Full mode accepts --no-backup and --no-attachments.
- Replace guessable aliases with fresh keyed pseudonyms, or use a private key for repeatability. Start a fresh vault when migrating. Add --strict-privacy and --no-logs.
- Add a separate retention preview with explicit --apply for verified old backups. Existing records and copies are not automatically purged.

## [0.7.2](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.7.2) - 2026-12-17

- Remove five unused icons and the test exemption for the old PDF icon.
- Clarify the scope of consent, licensing, trademark attribution and private correction or removal requests.

## [0.7.1](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.7.1) - 2026-12-17

- Remove legacy input, output, backups and screenshots from reachable project history. Remove personal profile references in earlier documentation and use GitHub noreply addresses for contributor metadata.
- Recreate the eight earlier annotated tags on sanitized commits under the one-time privacy exception. Read VERSIONING.md and use a fresh clone. External copies are outside this cleanup.

## [0.7.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.7.0) - 2026-12-17

- Add 18 regression checks for conversion, relative links, fixture reproducibility, stable IDs, notes, validation, backups, restricted exports and PDF output.
- Run ShellCheck and the core suite on Linux with Python 3.10, 3.12 and 3.14. Check the optional PDF installation on Python 3.12.

## [0.6.1](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.6.1) - 2026-12-17

- Add English and Russian quick starts, workflow notes, Obsidian navigation, migration, privacy and troubleshooting guidance.
- Document contribution rules and a private reporting route for sensitive data.

## [0.6.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.6.0) - 2026-12-17

- Run bash install.sh for offline core setup or bash install.sh --pdf for a pinned, project-local PDF environment.
- Add doctor and doctor --pdf to check the workspace, dependency versions and local Unicode font availability.

## [0.5.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.5.0) - 2026-12-17

- Replace the shell processing pipeline with a local Python 3.10+ converter. Keep update.sh and build.sh as wrappers. Start with an empty output folder, then re-import by filename.
- Generate relative links, preserve separate notes, back up regenerated summaries and index only available files. Publish a reproducible example vault.
- Add --dry-run, --no-contacts and --redact. Backups always contain source records. PDF generation now requires explicit --pdf and fpdf2.

## [0.4.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.4.0) - 2026-12-17

- Publish three fictional profiles and one example vCard. Remove historical screenshots, animations and personal examples from the current documentation.
- Retain the scope of historical consent in RIGHTS.md. Use authorized local files as the starting point for the guide.

## [0.3.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.3.0) - 2026-12-17

- Stop tracking input, backup and output directories. Preserve the history of earlier demonstrations. Read PRIVACY.md before updating an existing checkout.
- Create private workspace directories and ignore common resume files and local settings.

## [0.2.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.2.0) - 2026-12-17

- Keep source files after conversion. Use separate paths for source, destination and backup and run without elevated privileges.
- Stop on command failures, isolate temporary files, handle spaces in filenames and replace the index only after a successful rebuild.

## [0.1.0](https://github.com/bormaxi8080/linkedin2md/releases/tag/v0.1.0) - 2026-12-17

- Record the first numbered release of the existing Bash workflow for JSON Resume, Markdown, PDF and contact cards. Earlier commits were unversioned.
- Document release checks, annotated tags and the compatibility policy for 0.x.
