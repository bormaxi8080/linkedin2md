"""Local JSON Resume conversion. Only generated artifacts are replaced."""
import argparse
import hashlib
import hmac
import secrets
import stat
import time
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
from urllib.parse import quote
import uuid

ROOT = Path(__file__).resolve().parent
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
SECTIONS = ("work", "volunteer", "education", "awards", "certificates",
            "publications", "skills", "languages", "interests", "projects", "references")
SIDECARS = {".pdf": ".original.pdf", ".vcf": ".vcf", ".jpeg": ".jpeg", ".jpg": ".jpg"}


def read_profile(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    basic = data.get("basics") if isinstance(data, dict) else None
    if not isinstance(basic, dict) or not isinstance(basic.get("name"), str) or not basic["name"].strip():
        raise ValueError(f"{path.name}: expected a nonempty basics.name")
    for section in SECTIONS:
        entries = data.get(section) or []
        if not isinstance(entries, list) or not all(isinstance(row, dict) for row in entries):
            raise ValueError(f"{path.name}: invalid {section} section")
    return data


def plain(value):
    if isinstance(value, list):
        return ", ".join(filter(None, map(plain, value)))
    if isinstance(value, dict):
        return " · ".join(filter(None, map(plain, value.values())))
    return "" if value is None else " ".join(str(value).split())


def md(value):
    # Keep imported text out of HTML and Markdown link syntax.
    return re.sub(r"([\\*_\[\]<>!|#~`])", r"\\\1", plain(value))


def resume(data):
    basic = data["basics"]
    lines = ["# " + md(basic["name"])]
    for field in ("label", "location", "email", "phone", "url", "profiles", "summary"):
        if plain(basic.get(field)):
            lines.append(md(basic[field]))
    for section in SECTIONS:
        if not data.get(section):
            continue
        lines.append("## " + section.title())
        for row in data[section]:
            lines.append("\n".join(f"- **{md(k)}** {md(v)}" for k, v in row.items() if plain(v)))
    return "\n\n".join(filter(None, lines)) + "\n"


def link(label, path):
    return f"[{label}]({quote(str(path), safe='/')})"


def links(folder, index=False):
    key = folder.name
    prefix = f"resume/{key}/" if index else ""
    kinds = [("Summary", ".summary.md")] if index else []
    kinds += [("Markdown", ".md"), ("PDF", ".pdf"), ("Original PDF", ".original.pdf"),
              ("JSON", ".resume.json"), ("vCard", ".vcf"), ("Photo", ".jpeg"), ("Photo", ".jpg")]
    return " · ".join(link(label, prefix + key + suffix) for label, suffix in kinds
                      if (folder / (key + suffix)).is_file())


def summary(folder, data, ident):
    basic = data["basics"]
    return (f"# {md(basic['name'])}\n\nProfile ID: {ident}\n\n"
            f"{md(basic.get('label'))}\n\n{links(folder)}\n\n"
            "[All profiles](../../profiles.md)\n\n## Notes\n\n[Open personal notes](notes.md)\n")


def rebuild(output, dry=False):
    root = output / "resume"
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Expected a local resume directory")
    rows = ["# Profiles"]
    for folder in sorted(root.iterdir(), key=lambda p: p.name.casefold()):
        if folder.is_symlink() or not folder.is_dir() or folder.name.startswith("."):
            continue
        record = folder / (folder.name + ".resume.json")
        if not record.is_file() or record.is_symlink():
            continue
        basic = read_profile(record)["basics"]
        title = " · ".join(md(basic[k]) for k in ("name", "label") if basic.get(k))
        rows.append(f"## {title}\n\n{links(folder, True)}")
    if not dry:
        with tempfile.TemporaryDirectory(dir=output) as tmp:
            draft = Path(tmp) / "profiles.md"
            draft.write_text("\n\n".join(rows) + "\n", encoding="utf-8")
            draft.replace(output / "profiles.md")
    print(f"Index: {len(rows)-1} profiles" + (" (dry run)" if dry else ""))


def safe_dir(path):
    if not str(path).strip():
        raise ValueError("Empty data directory")
    path = Path(os.path.abspath(path))
    if path == Path(path.anchor) or path == Path.home() or path == ROOT:
        raise ValueError("Use a dedicated data directory")
    if path.is_symlink():
        raise ValueError("Directory symlinks are not supported")
    resolved = path.resolve()
    if resolved in (Path(resolved.anchor), Path.home(), ROOT):
        raise ValueError("Use a dedicated data directory")
    return resolved


def discover(source):
    if not source.is_dir():
        raise ValueError("Input directory does not exist")
    groups = {}
    for path in sorted(source.iterdir()):
        if path.name.startswith(".") or not path.is_file():
            continue
        if path.is_symlink():
            raise ValueError("Input symlinks are not supported")
        suffix = ".resume.json" if path.name.endswith(".resume.json") else path.suffix
        if suffix not in (".resume.json", ".json", *SIDECARS):
            continue
        key = path.name[:-len(suffix)]
        if not key.strip() or key.startswith(".") or any(ord(c) < 32 for c in key):
            raise ValueError("Invalid profile filename")
        kind = SIDECARS.get(suffix, ".resume.json")
        group = groups.setdefault(key, {})
        if kind in group:
            raise ValueError("Duplicate source for the same profile")
        group[kind] = path
    if not groups:
        raise ValueError("No JSON Resume files found")
    if len({k.casefold() for k in groups}) != len(groups):
        raise ValueError("Ambiguous profile names differing only in case")
    for key, group in groups.items():
        if ".resume.json" not in group:
            raise ValueError(f"{key}: attachments require a matching JSON Resume")
        read_profile(group[".resume.json"])
    return groups


def save_backup(path, backup):
    if backup is None:
        return path
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    folder = backup / digest
    if folder.is_symlink():
        raise ValueError("Unsafe backup path")
    folder.mkdir(exist_ok=True)
    dest = folder / path.name
    if dest.is_symlink():
        raise ValueError("Unsafe backup file")
    if not dest.exists():
        with tempfile.TemporaryDirectory(dir=backup) as temp:
            draft = Path(temp) / "copy"
            shutil.copyfile(path, draft)
            draft.replace(dest)
    if hashlib.sha256(dest.read_bytes()).hexdigest() != digest:
        raise ValueError("Backup verification failed")
    return dest


def project(data, key, mode):
    if mode == "full":
        return data
    if mode == "redacted":
        # Whitelist aggregate counts only. Never copy arbitrary text, files or URLs.
        counts = [f"{section}: {len(data[section])}" for section in SECTIONS if data.get(section)]
        return {"basics": {"name": key, "summary": ", ".join(counts)}}
    def strip(value):
        if isinstance(value, dict):
            return {k: strip(v) for k, v in value.items()
                    if k.lower() not in {"email", "phone", "profiles", "url", "image",
                                         "website", "address", "location", "contact"}}
        if isinstance(value, list):
            return [strip(item) for item in value]
        return value
    return strip(data)


def publish(source_key, files, root, backup, mode, options):
    key = source_key
    if mode == "redacted":
        alias = hmac.digest(options.alias_secret, b"profile:" + source_key.encode(), "sha256")
        key = "Profile-" + alias.hex()[:32]
    dest = root / key
    if dest.is_symlink() or (dest.exists() and not dest.is_dir()):
        raise ValueError("Unsafe profile directory")
    if dest.exists() and any(p.is_symlink() for p in dest.iterdir()):
        raise ValueError("Profile symlinks are not supported")
    old = dest / (key + ".summary.md")
    if old.is_symlink() or (dest / "notes.md").is_symlink():
        raise ValueError("Unsafe notes file")
    ident = uuid.uuid5(uuid.NAMESPACE_URL, "linkedin2md/" + key)
    if old.is_file():
        match = re.search(r"^Profile ID: ([0-9a-fA-F-]{36})", old.read_text(encoding="utf-8"), re.M)
        if match:
            ident = uuid.UUID(match.group(1))
    with tempfile.TemporaryDirectory(dir=root) as temp:
        draft = Path(temp) / key
        draft.mkdir()
        record = save_backup(files[".resume.json"], backup)
        data = project(read_profile(record), key, mode)
        if mode == "full" and not options.no_attachments:
            for suffix, file in files.items():
                if suffix != ".resume.json":
                    shutil.copyfile(save_backup(file, backup), draft / (key + suffix))
        (draft / (key + ".resume.json")).write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        text = resume(data)
        (draft / (key + ".md")).write_text(text, encoding="utf-8")
        if options.pdf:
            from pdf_export import render
            render(text, draft / (key + ".pdf"), options.font, options.pdf_theme)
        dest.mkdir(exist_ok=True)
        for file in draft.iterdir():
            file.replace(dest / file.name)
        notes = dest / "notes.md"
        if not notes.exists():
            with notes.open("x", encoding="utf-8") as stream:
                stream.write("# Notes\n")
        if not old.exists() or options.regenerate:
            if old.exists():
                save_backup(old, backup)
            card = draft / old.name
            card.write_text(summary(dest, data, ident), encoding="utf-8")
            card.replace(old)
        (dest / "artifacts").mkdir(exist_ok=True)


def convert(args):
    source, output, backup = map(safe_dir, [args.input, args.output, args.backup])
    paths = (source, output, backup)
    if len(set(paths)) != 3 or any(a in b.parents for a in paths for b in paths):
        raise ValueError("Input, output and backup must be separate, non-nested directories")
    mode = "redacted" if args.redact else "no-contacts" if args.no_contacts else "full"
    if args.strict_privacy and (args.with_backup or args.alias_key):
        raise ValueError("Strict mode requires fresh random aliases without backups")
    if args.alias_key and not args.redact:
        raise ValueError("--alias-key requires --redact")
    use_backup = args.with_backup or (not args.no_backup and mode == "full")
    if args.regenerate and not use_backup:
        raise ValueError("Summary replacement requires explicit backup protection")
    signature = mode
    if args.no_attachments and mode == "full":
        signature += "-no-attachments"
    if mode == "redacted":
        args.alias_secret = secrets.token_bytes(32)
        if args.alias_key:
            keyfile = args.alias_key
            if keyfile.is_symlink() or not keyfile.is_file() or any(
                p in keyfile.resolve().parents for p in (*paths, ROOT)
            ):
                raise ValueError("Use a private key file outside the checkout and data folders")
            info = keyfile.stat()
            if (os.name == "posix" and (stat.S_IMODE(info.st_mode) & 0o077 or info.st_uid != os.getuid())) or info.st_size != 32:
                raise ValueError("Key must be 32 random bytes and private to this user")
            args.alias_secret = keyfile.read_bytes()
        elif output.is_dir() and any(output.iterdir()):
            raise ValueError("Random aliases require a fresh output directory")
        signature += "-" + hmac.digest(args.alias_secret, b"vault-v1", "sha256").hex()[:32]
    if use_backup and backup.exists() and os.name == "posix" and (
        backup.stat().st_mode & 0o077 or backup.stat().st_uid != os.getuid()
    ):
        raise ValueError("Use a private backup directory owned by you (mode 0700)")
    marker = output / ".linkedin2md-mode"
    root = output / "resume"
    if marker.is_symlink() or root.is_symlink():
        raise ValueError("Unsafe output directory")
    if marker.exists():
        if marker.read_text(encoding="utf-8").strip() != signature:
            raise ValueError("Choose a separate output directory for each privacy mode")
    elif output.exists() and any(output.iterdir()):
        raise ValueError("Use a fresh output directory for the first import")
    groups = discover(source)
    if args.dry_run:
        print(f"Dry run: {len(groups)} profiles, mode={mode}. No writes.")
        return
    for path in ([root, backup] if use_backup else [root]):
        path.mkdir(exist_ok=True, parents=True)
    marker.write_text(signature + "\n", encoding="utf-8")
    for key, files in groups.items():
        publish(key, files, root, backup if use_backup else None, mode, args)
    rebuild(output)


def prune(args):
    """Expire only intact, single-link copies in digest-named folders."""
    folder = safe_dir(args.backup)
    days = args.backup_retention_days
    if not folder.is_dir() or days < 1:
        raise ValueError("Supply an existing backup directory and a positive retention period")
    cutoff = time.time() - days * 86400
    count = 0
    for bucket in folder.iterdir():
        if (not re.fullmatch("[a-f0-9]{64}", bucket.name)
                or bucket.is_symlink() or not bucket.is_dir()):
            continue
        for item in bucket.iterdir():
            info = item.lstat()
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_mtime >= cutoff:
                continue
            if hashlib.sha256(item.read_bytes()).hexdigest() != bucket.name:
                continue
            if args.apply:
                item.unlink()
            count += 1
    print(f"{count} verified backup files " + ("removed" if args.apply else "eligible for removal"))


def doctor(args):
    from importlib.metadata import version, PackageNotFoundError
    print(f"linkedin2md {VERSION} · Python {sys.version.split()[0]}")
    workspace = Path("workspace")
    target = workspace if workspace.exists() else Path.cwd()
    if not target.is_dir() or not os.access(target, os.W_OK) or target.is_symlink():
        raise ValueError("Workspace is not writable or is a symlink")
    print("Workspace: writable" if workspace.exists() else "Workspace: run bash install.sh to initialize")
    if args.pdf:
        from pdf_export import find_font
        for line in (ROOT / "requirements-pdf.txt").read_text().splitlines():
            if "==" not in line or line.startswith("#"):
                continue
            package, expected = line.split()[0].split("==")
            try:
                actual = version(package)
            except PackageNotFoundError as exc:
                raise ValueError(f"Missing {package}. Run bash install.sh --pdf") from exc
            if actual != expected:
                raise ValueError(f"{package} {actual} installed, expected {expected}")
            print(f"{package}: {actual}")
        print("PDF font:", find_font(args.font))
    print("Ready")


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=VERSION)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("doctor", help="Check local prerequisites")
    check.add_argument("--pdf", action="store_true", help="Check the optional PDF stack")
    check.add_argument("--font", type=Path)
    convert_cmd = commands.add_parser("convert", help="Import local JSON Resume files")
    for name in ("input", "output"):
        convert_cmd.add_argument("--" + name, type=Path, default=Path("workspace") / name)
    convert_cmd.add_argument("--backup", "--backup-dir", type=Path, default=Path("workspace/backup"))
    policy = convert_cmd.add_mutually_exclusive_group()
    policy.add_argument("--no-backup", action="store_true", help="Do not retain extra input copies")
    policy.add_argument("--with-backup", action="store_true", help="Keep originals even for restricted exports")
    convert_cmd.add_argument("--no-attachments", action="store_true", help="Omit supplied attachments")
    convert_cmd.add_argument("--no-logs", action="store_true", help="Suppress normal output and file-specific errors")
    convert_cmd.add_argument("--alias-key", type=Path, help="Private 32-byte HMAC key for stable redacted IDs")
    expiry = commands.add_parser("prune-backups", help="Preview expiration by backup file age")
    expiry.add_argument("--backup", "--backup-dir", type=Path, required=True)
    expiry.add_argument("--backup-retention-days", type=int, required=True)
    expiry.add_argument("--apply", action="store_true", help="Delete eligible backup copies")
    convert_cmd.add_argument("--regenerate", action="store_true", help="Back up and rebuild summary cards")
    convert_cmd.add_argument("--pdf", action="store_true", help="Generate PDFs with fpdf2")
    convert_cmd.add_argument("--pdf-theme", choices=("default", "minimal", "osintech"),
                             help="Select an optional PDF palette (requires --pdf)")
    convert_cmd.add_argument("--font", type=Path, help="Local Unicode TTF for PDF generation")
    modes = convert_cmd.add_mutually_exclusive_group()
    modes.add_argument("--no-contacts", action="store_true", help="Omit structured contact fields and attachments")
    modes.add_argument("--strict-privacy", action="store_true", help="Fresh aliases, counts only, no backup or logs")
    modes.add_argument("--redact", action="store_true", help="Use profile aliases and section counts only")
    index_cmd = commands.add_parser("index", help="Rebuild the vault index")
    index_cmd.add_argument("--output", type=Path, default=Path("workspace/output"))
    for cmd in (convert_cmd, index_cmd):
        cmd.add_argument("--dry-run", action="store_true", help="Check inputs without writing files")
    args = parser.parse_args()
    if getattr(args, "pdf_theme", None) and not args.pdf:
        parser.error("--pdf-theme requires --pdf")
    try:
        if args.command == "doctor":
            doctor(args)
        elif args.command == "prune-backups":
            prune(args)
        elif args.command == "convert":
            if args.strict_privacy:
                args.redact = args.no_logs = True
            if args.no_logs:
                from contextlib import redirect_stdout, redirect_stderr
                with open(os.devnull, "w") as sink, redirect_stdout(sink), redirect_stderr(sink):
                    convert(args)
            else:
                convert(args)
        else:
            rebuild(safe_dir(args.output), args.dry_run)
    except (OSError, ValueError, RuntimeError, ImportError) as exc:
        if getattr(args, "no_logs", False) or getattr(args, "redact", False):
            parser.exit(1, "Conversion failed. Check private paths, input and mode.\n")
        parser.exit(1, f"linkedin2md: {exc}\n")


if __name__ == "__main__":
    main()
