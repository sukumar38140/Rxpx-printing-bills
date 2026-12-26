# RxPx-Billing-Form

Patient bill maker for RxPx Hospitals. Choose a **Pharmacy bill** or **Investigation bill**, fill in the editable bill details, then preview, print or download. Hospital address, GSTIN and drug licences are prefilled and editable. It is a single HTML file that works offline on a computer or a phone.

## Use it

Open `index.html` in Chrome, or upload it to any web host (no server code needed).

On Vercel, import this repo and deploy with the default settings. `vercel.json` skips the install and build steps, and `.vercelignore` publishes only `index.html`. Python is only used on your own computer, to rebuild `index.html` after changing a bill (see below).

1. Choose **Pharmacy bill** or **Investigation bill**.
2. The full form is editable. Hospital address, GSTIN and drug licence numbers are filled in by default; patient, claim, item and payment fields are optional.
3. Use **Preview bill**, **Open PDF**, **Save as PDF** or **Print bill**. Print on A4 at 100% scale.

## What's in the repo

| Path | What it is |
| --- | --- |
| `index.html` | The finished app: open or host this file |
| `src/app.html` | Source of the page: form, styles and script |
| `templates/` | The two patient bill PDFs |
| `assets/` | Drawings of the blank bills and the logo, used for the preview and printing |
| `tools/` | Scripts that remake `assets/` and build `index.html` |

## How it works

- The fill-in fields in the template PDFs set where patient, hospital, claim, item and payment values are printed.
- **Open PDF** and **Save as PDF** copy the blank template page into a new PDF, remove its interactive form widgets, and write final values at those positions with [pdf-lib](https://github.com/Hopding/pdf-lib).
- The on-screen preview and **Print bill** use a drawing of the blank bill with the same values laid on top, so the screen, the printout and the PDF match.
- Both bill types use the same itemized quantity, rate and amount columns.

## Change a bill

Edit `tools/make_templates.py` to change the bill layout, then regenerate the PDFs and preview assets:

```
npm install                      # gets pdf-lib
pip install reportlab pymupdf
python tools/make_templates.py
npm run assets                   # remakes assets/ from the PDFs
npm run build                    # writes index.html
```

To change the form itself, edit `src/app.html` and run `npm run build`.
