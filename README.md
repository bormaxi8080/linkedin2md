# linkedin2md

Convert authorized local JSON Resume files into Markdown notes for Obsidian. Keep PDF originals and vCards alongside a searchable profile index. No platform login is needed.

[Examples](examples/README.md) · [Privacy](PRIVACY.md) · [Changelog](CHANGELOG.md)

## Try the fictional examples

Run from the project root. Use a separate empty workspace for the demo.

```bash
bash install.sh
cp examples/input/* workspace/input/
bash update.sh "$PWD/workspace/input" "$PWD/workspace/output" "$PWD/workspace/backup"
bash build.sh "$PWD/workspace/output"
```

The wrappers use Python 3.10+ and leave the input files in place. Start with an empty output directory. The default conversion produces Markdown, JSON and supplied attachments. To generate additional PDFs, run `bash install.sh --pdf` to install pinned dependencies into `.venv`, then `./linkedin2md doctor --pdf` and run `./linkedin2md convert --pdf`.

[Browse the generated index](examples/output/profiles.md). Open `workspace/output` as a vault in Obsidian. Start with `profiles.md`.

## Responsible use

Use documents you own or have permission to process. Respect platform terms, privacy and applicable agreements. This project is independent of LinkedIn. It neither collects profiles from LinkedIn nor requires browser extensions.

## License

The [MIT License](LICENSE) covers the original scripts. See [profile and media rights](RIGHTS.md) for historical demonstrations.

[Support this project](https://www.buymeacoffee.com/osintech)
