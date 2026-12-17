# Obsidian

Open the output directory as a vault and pin `profiles.md`. Each entry links to the available files for that record. The summary links back to the index and to a separate notes file.

Write manual observations in `notes.md` and keep supporting material in the profile’s `artifacts/` folder. Use explicit relative links to connect notes. Opening graph view can expose names and relationships, so review screenshots before publishing.

Run `./linkedin2md index --output workspace/vault` after adding attachments manually. Run the import with `--regenerate` to refresh links inside summaries. Existing notes stay in place.
