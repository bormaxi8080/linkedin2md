# linkedin2md

[![Buy Me a Coffee](site/buy-me-a-coffee.svg)](https://buymeacoffee.com/osintech)

[Quick start](https://bormaxi8080.github.io/linkedin2md/) · OSINTech
![Diana on the linkedin2md cover — JSON Resume to Markdown](assets/promo/banner.webp)

Turn local [JSON Resume](https://jsonresume.org/) files into a linked collection of Markdown profiles. Open the folder in Obsidian, browse it on disk or generate PDFs for offline reading.

**[Explore the example vault](examples/output/profiles.md)** · [Русский](README.ru.md) · [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md)

## Try it with fictional data

Use Python 3.10+ and Bash on macOS or Linux. From a fresh checkout, run these commands as your normal user. The Markdown workflow runs offline with the Python standard library.

```bash
bash install.sh
./linkedin2md convert --input examples/input --dry-run
./linkedin2md convert --input examples/input
```

Open `workspace/output/profiles.md`. You should see three profiles, including a Cyrillic example. Follow a summary link and add a note to `notes.md`. Repeating the import preserves that file.

### One profile, three formats

Compare Alex Example’s fictional [JSON résumé](examples/input/Alex_Example.resume.json) with the [Markdown profile](examples/output/resume/Alex_Example/Alex_Example.md). With the optional PDF renderer installed, add `--pdf` to produce a printable copy.

<details>
<summary>Preview the work and skills sections of the generated PDF</summary>

![Excerpt from the fictional Alex Example PDF](assets/promo/example.webp)

</details>

## Import your own records

Keep your working vault separate from the demo. Use only material you are authorized to process. Make a private directory named `resumes` in your home folder and put your files there.

```bash
./linkedin2md convert --input "$HOME/resumes" --output workspace/vault --backup workspace/private-backup
./linkedin2md index --output workspace/vault
```

| Local input | Result |
| --- | --- |
| `Alex.resume.json` or `Alex.json` with `basics.name` | Markdown resume, source JSON, summary, notes and index entry |
| `Alex.pdf` | Original PDF preserved separately |
| `Alex.vcf` | Contact card linked without parsing |
| `Alex.jpg` or `Alex.jpeg` | Linked photo |
| `--pdf` | Additional PDF rendered from the resume |

The filename stem identifies a profile. Every attachment needs a matching JSON file. The converter reads local files only. It does not extract text from PDFs or collect data from websites.

## Choose an output mode

| Option | What changes |
| --- | --- |
| `--dry-run` | Validate inputs and directories without writing |
| `--no-contacts` | Omit standard contact fields and attachments. Names and free text remain. |
| `--redact` | Export fresh aliases and section counts only. Use `--alias-key` for repeatable pseudonyms |
| `--strict-privacy` | Fresh aliases, counts only, no original backups or conversion logs |
| `--no-backup` / `--no-attachments` | Skip extra copies or attachments independently in full mode |
| `--regenerate` | Back up and rebuild summary cards, preserving separate notes |

**Use a fresh directory for each mode.** Restricted exports skip backups by default. `--with-backup` stores the original JSON privately and is incompatible with strict mode. Full mode backs up originals by default. Review every export before sharing. Read [privacy and migration](PRIVACY.md) before using real records.

## Optional PDFs

```bash
bash install.sh --pdf
./linkedin2md doctor --pdf
./linkedin2md convert --input examples/input --pdf --regenerate
```

This optional step uses the network to install [pinned packages](requirements-pdf.txt) into `.venv`. Use `--font /path/to/font.ttf` to select a local Unicode font that covers your languages and permits embedding.

## Guides

- [Installation and diagnostics](docs/installation.md)
- [File layout, backups and repeat imports](docs/architecture.md)
- [Examples and migration from the Bash scripts](docs/examples.md)
- [Obsidian notes and navigation](docs/obsidian.md)
- [Design history](docs/research-notes.md) and [troubleshooting](docs/troubleshooting.md)
- [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Versioning](VERSIONING.md)

## Checks

Run `python3 -B -m unittest discover -s tests -v`. The [test guide](CONTRIBUTING.md) covers PDF tests and ShellCheck. [GitHub Actions](https://github.com/bormaxi8080/linkedin2md/actions/workflows/checks.yml) checks Python 3.10, 3.12 and 3.14 on Linux.

## Responsible use and license

Process only lawfully obtained documents. Respect the rights of the people represented, contractual obligations and platform terms. Permission from a profile owner does not waive a platform’s rules. This independent project has no affiliation with LinkedIn.

The [MIT License](LICENSE) covers original software and fictional fixtures. Diana appears on the cover with permission. The [banner has separate terms](assets/promo/RIGHTS.md). See [profile and media rights](RIGHTS.md).

## Publication checks

PDF installation requires Python 3.11+ and compatible wheels. Markdown still supports Python 3.10+. In a fresh clone, enable the staged and outgoing checks with `git config --local core.hooksPath .githooks`. If you use existing hooks, integrate the two scripts manually. Inspect changes before pushing. CI runs after upload.

## PDF · OSINTech

Choose a print palette with `--pdf --pdf-theme osintech` or `--pdf --pdf-theme minimal`. The default palette stays unchanged.
