"""Generate blank RxPx pharmacy and investigation bills with hospital details.

Run this before `tools/make_assets.py` after changing the bill layout.
Needs ReportLab.
"""
from pathlib import Path
import json

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
LOGO = ROOT / "assets" / "logo.png"
HOSPITAL_DEFAULTS = json.loads((ROOT / "tools" / "hospital_defaults.json").read_text(encoding="utf-8"))
PAGE_W, PAGE_H = A4
ORANGE = colors.HexColor("#F68F01")
INK = colors.HexColor("#242B31")
MUTED = colors.HexColor("#5D6971")
PALE = colors.HexColor("#FFF4E6")
ROWS = 15


def field(pdf, name, x, y, width, height=13, size=8, maxlen=100):
    pdf.acroForm.textfield(
        name=name,
        x=x,
        y=y,
        width=width,
        height=height,
        borderWidth=0,
        fillColor=colors.white,
        textColor=INK,
        forceBorder=False,
        fontName="Helvetica",
        fontSize=size,
        maxlen=maxlen,
    )


def label(pdf, text, x, y, size=8, bold=False, color=INK):
    pdf.setFillColor(color)
    pdf.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    pdf.drawString(x, y, text)


def line(pdf, x1, y1, x2, y2, color=colors.HexColor("#B8C5C9"), width=0.55):
    pdf.setStrokeColor(color)
    pdf.setLineWidth(width)
    pdf.line(x1, y1, x2, y2)


def section(pdf, text, x, y, width, color):
    pdf.setFillColor(color)
    pdf.roundRect(x, y - 4, width, 16, 3, fill=1, stroke=0)
    label(pdf, text, x + 7, y, 8, True, colors.white)


def make_bill(filename, title, type_label, accent):
    path = TEMPLATES / filename
    pdf = canvas.Canvas(str(path), pagesize=A4, pageCompression=1)
    pdf.setTitle("RxPx Hospitals " + title)
    pdf.setAuthor("RxPx Hospitals")
    pdf.setSubject("Blank patient bill template with default hospital details")

    pdf.setStrokeColor(accent)
    pdf.setLineWidth(1.2)
    pdf.roundRect(24, 24, PAGE_W - 48, PAGE_H - 48, 10, fill=0, stroke=1)
    logo = ImageReader(str(LOGO))
    iw, ih = logo.getSize()
    width, height = 120, 46
    scale = min(width / iw, height / ih)
    pdf.drawImage(logo, 36, 776, iw * scale, ih * scale, mask="auto")

    label(pdf, "Address:", 165, 804, 8.5, True, MUTED)
    address_lines = simpleSplit(HOSPITAL_DEFAULTS["address"], "Helvetica", 9, 352)
    if len(address_lines) > 2:
        raise ValueError("Hospital address does not fit in the two-line header")
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica", 9)
    for i, text in enumerate(address_lines):
        pdf.drawString(207, 804 - i * 10.35, text)
    label(pdf, "GSTIN:", 165, 779, 8.5, True, MUTED)
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica", 9)
    pdf.drawString(207, 779, HOSPITAL_DEFAULTS["gstin"])
    label(pdf, "Drug License Nos:", 165, 764, 8.5, True, MUTED)
    pdf.setFont("Helvetica", 8.5)
    licenses = HOSPITAL_DEFAULTS["drugLicense1"] + " / " + HOSPITAL_DEFAULTS["drugLicense2"]
    if pdf.stringWidth(licenses, "Helvetica", 8.5) > PAGE_W - 40 - 247:
        raise ValueError("Drug license numbers do not fit in the header")
    pdf.drawString(247, 764, licenses)
    line(pdf, 35, 758, PAGE_W - 35, 758, accent, 1)

    pdf.setFillColor(ORANGE)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(PAGE_W / 2, 738, title.upper())

    section(pdf, "BILL DETAILS", 35, 715, PAGE_W - 70, accent)
    label(pdf, "Bill No:", 43, 694, 8, True)
    field(pdf, "Bill_No", 83, 690, 130, 14, maxlen=24)
    label(pdf, "Bill Date:", 235, 694, 8, True)
    field(pdf, "Date_Time", 286, 690, 145, 14, maxlen=24)
    label(pdf, "Payment Mode:", 445, 694, 8, True)
    field(pdf, "Payment_Mode", 515, 690, 44, 14, maxlen=20, size=7)
    line(pdf, 40, 686, PAGE_W - 40, 686)

    section(pdf, "PATIENT & ENCOUNTER DETAILS", 35, 668, PAGE_W - 70, accent)
    label(pdf, "Patient Name:", 43, 647, 8, True)
    field(pdf, "Patient_Name", 108, 643, 216, 14, maxlen=60)
    label(pdf, "Age:", 338, 647, 8, True)
    field(pdf, "Age", 361, 643, 58, 14, maxlen=15)
    label(pdf, "Gender:", 432, 647, 8, True)
    field(pdf, "Gender", 471, 643, 88, 14, maxlen=15)

    label(pdf, "Phone:", 43, 628, 8, True)
    field(pdf, "Phone_Number", 77, 624, 128, 14, maxlen=20)
    label(pdf, "MR No:", 220, 628, 8, True)
    field(pdf, "MR_No", 258, 624, 115, 14, maxlen=24)
    label(pdf, "OP / IP No:", 388, 628, 8, True)
    field(pdf, "OPIP_No", 442, 624, 117, 14, maxlen=24)

    label(pdf, "Patient Address:", 43, 609, 8, True)
    field(pdf, "Patient_Address", 119, 605, 440, 14, maxlen=100)
    label(pdf, "Treating Doctor:", 43, 590, 8, True)
    field(pdf, "Doctor_Name", 119, 586, 213, 14, maxlen=60)
    label(pdf, "Specialty:", 344, 590, 8, True)
    field(pdf, "Specialty", 391, 586, 168, 14, maxlen=40)
    line(pdf, 40, 579, PAGE_W - 40, 579)

    section(pdf, "INSURANCE / CLAIM DETAILS", 35, 561, PAGE_W - 70, accent)
    label(pdf, "Insurer / TPA:", 43, 540, 8, True)
    field(pdf, "Insurer", 107, 536, 216, 14, maxlen=60)
    label(pdf, "Policy No:", 338, 540, 8, True)
    field(pdf, "Policy_No", 387, 536, 172, 14, maxlen=35)
    label(pdf, "Member / Card ID:", 43, 521, 8, True)
    field(pdf, "Member_ID", 126, 517, 197, 14, maxlen=35)
    label(pdf, "Claim / Pre-auth No:", 338, 521, 8, True)
    field(pdf, "Claim_No", 431, 517, 128, 14, maxlen=35)
    line(pdf, 40, 510, PAGE_W - 40, 510)

    left, right = 40, PAGE_W - 40
    top = 497
    pdf.setFillColor(PALE)
    pdf.rect(left, top - 7, right - left, 19, fill=1, stroke=0)
    label(pdf, "S.No.", 43, top, 7.5, True, ORANGE)
    label(pdf, "Code", 72, top, 7.5, True, ORANGE)
    label(pdf, type_label, 119, top, 7.5, True, ORANGE)
    pdf.setFont("Helvetica-Bold", 7.5)
    pdf.setFillColor(ORANGE)
    pdf.drawRightString(391, top, "QTY")
    pdf.drawRightString(471, top, "RATE (Rs.)")
    pdf.drawRightString(555, top, "AMOUNT (Rs.)")

    row_height = 18
    first_baseline = 476
    for i in range(ROWS):
        baseline = first_baseline - i * row_height
        label(pdf, str(i + 1), 46, baseline, 7.5, False, MUTED)
        field(pdf, f"Item_{i + 1}_Code", 68, baseline - 4, 45, 13, 7, 16)
        field(pdf, f"Item_{i + 1}_Description", 116, baseline - 4, 224, 13, 7.5, 80)
        field(pdf, f"Item_{i + 1}_Quantity", 347, baseline - 4, 45, 13, 7.5, 12)
        field(pdf, f"Item_{i + 1}_Unit_Price", 399, baseline - 4, 73, 13, 7.5, 14)
        field(pdf, f"Item_{i + 1}_Amount", 482, baseline - 4, 75, 13, 7.5, 14)
        line(pdf, left, baseline - 7, right, baseline - 7, colors.HexColor("#E2E7E8"), 0.35)

    bottom = first_baseline - (ROWS - 1) * row_height - 13
    line(pdf, 40, bottom, PAGE_W - 40, bottom, accent, 0.8)
    label(pdf, "Amount in Words:", 43, bottom - 21, 8, True)
    field(pdf, "Amount_In_Words", 126, bottom - 25, 277, 14, 8, 100)

    summary_x, value_x, value_w = 416, 493, 65
    summary_y = bottom - 17
    summary = [
        ("Total Amount:", "Total_Amount"),
        ("Discount:", "Discount_Amount"),
        ("Paid Amount:", "Paid_Amount"),
        ("Due Amount:", "Due_Amount"),
    ]
    for i, (caption, name) in enumerate(summary):
        y = summary_y - i * 18
        label(pdf, caption, summary_x, y, 8, name in ("Total_Amount", "Due_Amount"))
        field(pdf, name, value_x, y - 4, value_w, 14, 8, 16)
    line(pdf, 40, bottom - 102, PAGE_W - 40, bottom - 102, accent, 0.8)

    sig_y = bottom - 126
    label(pdf, "Patient / Attendant Signature", 43, sig_y, 8, True, MUTED)
    label(pdf, "Authorized Signatory / Hospital Seal", 350, sig_y, 8, True, MUTED)
    line(pdf, 43, sig_y - 4, 240, sig_y - 4, colors.HexColor("#AEB8BD"), 0.5)
    line(pdf, 350, sig_y - 4, 553, sig_y - 4, colors.HexColor("#AEB8BD"), 0.5)

    pdf.showPage()
    pdf.save()
    print(f"{path.relative_to(ROOT)}")


def main():
    if not LOGO.is_file():
        raise SystemExit(f"Required logo file is missing: {LOGO}")
    TEMPLATES.mkdir(exist_ok=True)
    make_bill("RxPx_Hospitals_Pharmacy_Bill.pdf", "Pharmacy Bill", "Medicine / Particulars", ORANGE)
    make_bill("RxPx_Hospitals_Lab_Bill.pdf", "Investigation Bill", "Test / Procedure", ORANGE)


if __name__ == "__main__":
    main()
