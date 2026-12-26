# RxPx-Billing-Form

Billing form for RxPx Hospitals. Choose a **Pharmacy invoice** or **Investigation invoice**, enter patient and encounter details, itemized charges and insurer / TPA references, then print the invoice or open it as a filled PDF. It is a single HTML file that works offline on a computer or a phone.

## Use it

Open `index.html` in Chrome, or upload it to any web host (no server code needed).

On Vercel, import this repo and deploy with the default settings. `vercel.json` skips the install and build steps, and `.vercelignore` publishes only `index.html`. Python is only used on your own computer, to rebuild `index.html` after changing a bill (see below).

1. Choose **Pharmacy invoice** or **Investigation invoice**.
2. Fill in the hospital, patient, encounter and insurer / TPA details, then add medicines, tests or procedures. Amounts (quantity × rate), total and balance due calculate automatically.
3. Tap **Open PDF** to go to the filled PDF, or **Print invoice** to print straight away. Print on A4 at 100% scale.

Patient details stay when you switch between the two bills. After a bill is printed or saved, the next bill number is suggested. Nothing you type is uploaded; only the last bill number of each type is kept in the browser.

The invoice layouts include fields commonly requested with insurance submissions (patient and encounter identifiers, treating doctor, insurer / TPA, policy and member IDs, claim / pre-authorization number, itemized charges, payment summary and signature areas). Insurer and TPA rules differ; these invoices do not replace claim forms or supporting records such as prescriptions, reports or discharge summaries.

## What's in the repo

| Path | What it is |
| --- | --- |
| `index.html` | The finished app: open or host this file |
| `src/app.html` | Source of the page: form, styles and script |
| `templates/` | The two claim-supporting invoice PDFs |
| `assets/` | Drawings of the blank bills and the logo, used for the preview and printing |
| `tools/` | Scripts that remake `assets/` and build `index.html` |

## How it works

- The fill-in fields in the template PDFs set where patient, hospital, claim, item and payment values are printed.
- **Open PDF** and **Save as PDF** copy the blank template page into a new PDF, remove its interactive form widgets, and write final values at those positions with [pdf-lib](https://github.com/Hopding/pdf-lib).
- The on-screen preview and **Print bill** use a drawing of the blank bill with the same values laid on top, so the screen, the printout and the PDF match.
- Both invoice types use the same itemized quantity, rate and amount columns.

## Change a bill

Edit `tools/make_templates.py` to change the invoice layout, then regenerate the PDFs and preview assets:

```
npm install                      # gets pdf-lib
pip install reportlab pymupdf
python tools/make_templates.py
npm run assets                   # remakes assets/ from the PDFs
npm run build                    # writes index.html
```

To change the form itself, edit `src/app.html` and run `npm run build`.
