"""Optional PDF output using an explicitly local Unicode font."""
from pathlib import Path
import os


def find_font(font=None):
    choice = font or os.environ.get("LINKEDIN2MD_FONT")
    candidates = [choice] if choice else [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).is_file() and os.access(candidate, os.R_OK):
            return Path(candidate)
    raise ValueError("Provide a readable Unicode TTF with --font")


def render(text, target, font=None):
    try:
        from fpdf import FPDF
    except ImportError as exc:
        raise RuntimeError("Install fpdf2 before using --pdf") from exc
    choice = find_font(font)
    pdf = FPDF()
    pdf.add_font("Resume", fname=str(choice))
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_page()
    for line in text.splitlines():
        heading = line.startswith("#")
        pdf.set_font("Resume", size=15 if heading else 10)
        pdf.set_text_color(*((20, 72, 94) if heading else (27, 37, 44)))
        content = line.lstrip("# ").replace("**", "")
        pdf.multi_cell(0, 8 if heading else 5, content, new_x="LMARGIN", new_y="NEXT")
    pdf.output(str(target))
