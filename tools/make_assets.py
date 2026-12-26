"""Export the invoice PDF pages as SVG backgrounds for the preview and print.

Run `tools/make_templates.py` first. Needs PyMuPDF.
"""
import re
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
ASSETS = ROOT / "assets"
BILLS = {
    "pharmacy": "RxPx_Hospitals_Pharmacy_Bill.pdf",
    "lab": "RxPx_Hospitals_Lab_Bill.pdf",
}


def main():
    ASSETS.mkdir(exist_ok=True)
    for kind, filename in BILLS.items():
        document = fitz.open(TEMPLATES / filename)
        try:
            svg = document[0].get_svg_image(text_as_path=True)
        finally:
            document.close()
        svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
        svg = re.sub(r">\s+<", "><", svg)
        (ASSETS / f"{kind}_bg.svg").write_text(svg, encoding="utf-8")
        print(f"assets/{kind}_bg.svg  {len(svg) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
