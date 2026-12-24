"""Inspect staged files or outgoing commits without printing private values."""
import argparse
import hashlib
from pathlib import PurePosixPath
import re
import subprocess
import sys

RISK = re.compile(
    rb"[\w.+-]+@(?!example\.com\b)[\w.-]+\.[a-z]{2,}"
    rb"|linkedin\.com/(?:in|pub)/[\w%-]+|BEGIN[:]VCARD"
    rb"|(?<!\w)\+?\d(?:[ ().-]?\d){9,14}(?!\w)"
    rb"|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:gh[pousr]_|github_pat_)[\w]{20,}"
    rb'|"(?:telephone|phoneNumber|firstName|lastName)"\s*:', re.I)
PRIVATE = {"input", "output", "images", "icons", "backups", "backup", "workspace",
           "logs", ".env", ".venv", ".ssh"}


def git(*args):
    return subprocess.check_output(["git", *args])


# Only reviewed, metadata-free exports qualify. Never exempt the directory.
ARTWORK = {
    "assets/promo/example.webp": "74d41784d775ecad591cc79e95a29ed0ba403fa10b738f7bece399a32182ffa7",
    "assets/promo/banner.webp": "2fec2f02251180d99ee7d90ef503c17eef8630d9918eed96243c2c56c8fcc4db",
}


def unsafe(path, data):
    if path in ARTWORK:
        return hashlib.sha256(data).hexdigest() != ARTWORK[path]
    name = PurePosixPath(path.lower())
    if name.suffix == ".json" and re.search(rb'"basics"\s*:', data):
        return True
    if RISK.search(path.encode()) or PRIVATE.intersection(name.parts) or name.name.startswith(".env."):
        return True
    if name.suffix in {".webp", ".png", ".jpg", ".jpeg", ".gif", ".vcf", ".pdf", ".zip", ".csv", ".log", ".key", ".pem", ".docx"}:
        return True
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return True
    return bool(b"\0" in data or RISK.search(data))


def unsafe_message(message):
    # GitHub adds co-authors when squashing an updated Dependabot branch.
    # Keep scanning the display name and reject any text after the mailbox.
    trailer = b"Signed-off-by: dependabot[bot] <support@" + b"github.com>"
    for line in message.split(b"\n"):
        if line == trailer:
            continue
        coauthor = re.fullmatch(
            rb"(Co-authored-by: [^<>]+) <[1-9][0-9]*\+[a-zA-Z0-9-]{1,39}@users\.noreply\.github\.com>",
            line,
        )
        if RISK.search(coauthor[1] if coauthor else line):
            return True
    return False


def check(ref, staged=False):
    if not staged and unsafe_message(git("show", "-s", "--format=%B", ref + "^{commit}")):
        sys.exit("Review private data in the commit message")
    files = {}
    for entry in git("ls-tree", "-rz", ref).split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        mode, kind, oid = meta.split()
        if mode not in (b"100644", b"100755") or kind != b"blob":
            sys.exit("Review non-regular files")
        files[path.decode()] = oid.decode()
    fixtures = hashlib.sha256()
    for line, (path, oid) in enumerate(sorted(files.items()), 1):
        if int(git("cat-file", "-s", oid)) > 2_000_000:
            sys.exit(f"Review oversized file at sorted tree entry {line}")
        data = git("cat-file", "blob", oid)
        if path.startswith(("examples/input/", "examples/output/")):
            fixtures.update(path.encode() + b"\0" + hashlib.sha256(data).digest())
        elif unsafe(path, data):
            sys.exit(f"Review possible private data at sorted tree entry {line}")
    if fixtures.hexdigest() != "5e11d91e1b4a9c2ecb77b86a6990e6afe71a58df464dca972c2ad332157be313":
        sys.exit("Review changes to the fictional examples")


def outgoing(head, base):
    check(head)
    if base and base.strip("0"):
        revisions = [head, "^" + base]
    else:
        revisions = [head, "--not", "--remotes=origin"]
    for rev in git("rev-list", *revisions).decode().splitlines():
        if rev != head:
            check(rev)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--push", action="store_true")
    parser.add_argument("--head")
    parser.add_argument("--base")
    args = parser.parse_args()
    if args.push:
        for line in sys.stdin:
            _, head, _, base = line.split()
            if head.strip("0"):
                outgoing(head, base)
    elif args.head:
        outgoing(args.head, args.base)
    else:
        check(git("write-tree").decode().strip(), staged=True)
