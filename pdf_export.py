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


PALETTES = {
    "default": ((20, 72, 94), (27, 37, 44)),
    "minimal": ((0, 0, 0), (32, 32, 32)),
    "osintech": ((35, 101, 67), (20, 44, 42)),
}


def render(text, target, font=None, theme=None):
    title_color, body_color = PALETTES[theme or "default"]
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
        pdf.set_text_color(*(title_color if heading else body_color))
        content = line.lstrip("# ").replace("**", "")
        pdf.multi_cell(0, 8 if heading else 5, content, new_x="LMARGIN", new_y="NEXT")
    pdf.output(str(target))
