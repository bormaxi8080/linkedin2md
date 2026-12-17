# Troubleshooting

| Symptom | What to check |
| --- | --- |
| No JSON Resume files | Use a flat input folder with .json or .resume.json files and a nonempty basics.name. |
| Missing attachment | Match the filename stem and use lowercase extensions. |
| Output directory rejected | Select a fresh, non-nested destination. Keep full and restricted exports separate. |
| Old links in summary | Review manual entries and rerun convert with --regenerate. Backups contain the earlier summary. |
| Missing PDF characters | Choose a local TTF covering the required scripts with --font. |
| Missing Python packages | Run bash install.sh --pdf and ./linkedin2md doctor --pdf. |
| Failed run | Fix the reported problem, repeat the import and rebuild the index. Check private backups before restoring anything. |

Share only minimal fictional reproductions. See [security reporting](../SECURITY.md).
