<!-- GENERATED from registry.json by scripts/build.py — do not edit by hand. -->

# Documents & PDF

PDF extraction/creation, OCR, document conversion.

**Intents:** extract text/tables from PDF; OCR a scan; convert Markdown/DOCX/HTML/EPUB; generate a PDF/report

| Tool | In → out | Interface |
|---|---|---|
| EasyOCR (`easyocr`) | image → text + boxes | library |
| LaTeX (TeX Live) (`latex`) | .tex → .pdf | cli |
| LibreOffice (headless) (`libreoffice`) | .docx, .xlsx, .pptx → .pdf, converted office file | cli, desktop-app |
| OCRmyPDF (`ocrmypdf`) | scanned PDF → searchable PDF | cli, library |
| Pandoc (`pandoc`) | document file → converted document | cli |
| pdfplumber (`pdfplumber`) | PDF → CSV/text/table cells | cli, library |
| Poppler (pdftotext) (`pdftotext`) | PDF → text, page images, info | cli |
| PyMuPDF (`pymupdf`) | PDF → text, page images, edited PDF | library |
| Tesseract OCR (`tesseract`) | image + language → text | cli, library |
| Typst (`typst`) | .typ markup + data → .pdf, .png | cli, library |

### EasyOCR (`easyocr`)

Neural OCR in Python; many languages/scripts, GPU optional.

- **Reach for it when:** OCR where Tesseract struggles (scene text, scripts)
- **Interface:** library
- **In → out:** image → text + boxes
- **Install:** `pip install easyocr`
- **Usage:** `import easyocr; r = easyocr.Reader(['en']); print(r.readtext('in.png'))`
- **Constraints:** headless n/a · GPU optional · network optional · linux, macos, windows
  - Downloads models on first use; heavier than Tesseract.
- **Alternatives:** tesseract, paddleocr
- **Verify:** known text detected with sane boxes
- **License:** Apache-2.0 · **Docs:** https://github.com/JaidedAI/EasyOCR · checked 2026-12-16

### LaTeX (TeX Live) (`latex`)

Classic typesetting for papers/books; huge package ecosystem.

- **Reach for it when:** academic paper/book PDF; math-heavy documents
- **Interface:** cli
- **In → out:** .tex → .pdf
- **Install:** `apt install texlive-latex-recommended`
- **Usage:** `pdflatex paper.tex`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Full TeX Live is gigabytes; install the smallest scheme that covers packages used.
- **Alternatives:** typst, pandoc
- **Verify:** no missing-package errors; PDF pages and references resolved (no ??)
- **License:** LPPL / GPL parts · **Docs:** https://www.tug.org/texlive/ · checked 2026-12-16

### LibreOffice (headless) (`libreoffice`)

Office suite with headless conversion: DOCX/XLSX/PPTX to PDF and between formats.

- **Reach for it when:** convert office docs to PDF headlessly; batch-convert spreadsheets/presentations
- **Interface:** cli, desktop-app
- **In → out:** .docx, .xlsx, .pptx → .pdf, converted office file
- **Install:** `apt install libreoffice`
- **Usage:** `libreoffice --headless --convert-to pdf in.docx`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Heavy install; one profile per concurrent run (use -env:UserInstallation for parallel jobs).
- **Alternatives:** pandoc
- **Verify:** PDF page count and a rendered page look right
- **License:** MPL-2.0 · **Docs:** https://www.libreoffice.org/ · checked 2026-12-16

### OCRmyPDF (`ocrmypdf`)

Adds an OCR text layer to scanned PDFs, making them searchable.

- **Reach for it when:** make a scanned PDF searchable
- **Interface:** cli, library
- **In → out:** scanned PDF → searchable PDF
- **Install:** `apt install ocrmypdf (or pip install ocrmypdf)`
- **Usage:** `ocrmypdf in.pdf out.pdf`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Pulls in Tesseract/Ghostscript; Windows route is WSL/Docker.
- **Alternatives:** tesseract
- **Verify:** pdftotext on output returns real text; page count unchanged
- **License:** MPL-2.0 · **Docs:** https://ocrmypdf.readthedocs.io/ · checked 2026-12-16

### Pandoc (`pandoc`)

Universal document converter: Markdown/HTML/DOCX/LaTeX/EPUB and more.

- **Reach for it when:** convert Markdown/DOCX/HTML/EPUB; docs pipeline source-of-truth conversion
- **Interface:** cli
- **In → out:** document file → converted document
- **Install:** `brew install pandoc (or apt install pandoc)`
- **Usage:** `pandoc in.md -f markdown -t html -s -o out.html`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - PDF output needs a LaTeX engine or another PDF engine installed.
- **Alternatives:** libreoffice, typst
- **Verify:** output opens; headings/tables/images survived (count them)
- **License:** GPL-2.0+ · **Docs:** https://pandoc.org/ · checked 2026-12-16

### pdfplumber (`pdfplumber`)

Machine-generated PDF text/character/table extraction with positions.

- **Reach for it when:** extract tables from generated PDFs; character-level PDF layout
- **Interface:** cli, library
- **In → out:** PDF → CSV/text/table cells
- **Install:** `pip install pdfplumber`
- **Usage:** `pdfplumber < in.pdf > out.csv`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Weak on scanned PDFs — OCR first.
- **Alternatives:** pymupdf
- **Verify:** table row/col counts vs visual page
- **License:** MIT · **Docs:** https://github.com/jsvine/pdfplumber · checked 2026-12-16

### Poppler (pdftotext) (`pdftotext`)

PDF utilities: text extraction, page info, rendering (pdftoppm), merging tools.

- **Reach for it when:** quick PDF text dump; PDF metadata/page count; render PDF pages
- **Interface:** cli
- **In → out:** PDF → text, page images, info
- **Install:** `apt install poppler-utils`
- **Usage:** `pdftotext in.pdf out.txt`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** pymupdf, pdfplumber
- **Verify:** pdfinfo pages; extracted text contains known words
- **License:** GPL-2.0+ · **Docs:** https://poppler.freedesktop.org/ · checked 2026-12-16

### PyMuPDF (`pymupdf`)

Fast PDF text/layout extraction, page rendering, editing in Python.

- **Reach for it when:** extract text/layout from PDF; render PDF pages to images; edit/merge PDFs
- **Interface:** library
- **In → out:** PDF → text, page images, edited PDF
- **Install:** `pip install pymupdf`
- **Usage:** `import pymupdf; doc = pymupdf.open('in.pdf'); print(doc[0].get_text())`
- **Constraints:** headless n/a · GPU none · network none · linux, macos, windows
  - AGPL — check before commercial closed-source use.
- **Alternatives:** pdfplumber, pdftotext
- **Verify:** page count and known text from page 1 extracted
- **License:** AGPL-3.0 (commercial available) · **Docs:** https://pymupdf.readthedocs.io/ · checked 2026-12-16

### Tesseract OCR (`tesseract`)

OCR engine: image/scan to text, many languages via traineddata.

- **Reach for it when:** OCR an image/scan to text
- **Interface:** cli, library
- **In → out:** image + language → text
- **Install:** `apt install tesseract-ocr`
- **Usage:** `tesseract scan.png out`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
  - Needs traineddata per language; preprocessing (deskew/threshold) decides quality.
- **Alternatives:** ocrmypdf, easyocr
- **Verify:** known words/numbers from the scan appear; check digits by eye
- **License:** Apache-2.0 · **Docs:** https://tesseract-ocr.github.io/tessdoc/ · checked 2026-12-16

### Typst (`typst`)

Modern typesetting: fast PDF generation from clean markup, scriptable.

- **Reach for it when:** generate polished PDFs from markup/data; report/invoice templates
- **Interface:** cli, library
- **In → out:** .typ markup + data → .pdf, .png
- **Install:** `cargo install typst-cli (or brew install typst)`
- **Usage:** `typst compile report.typ report.pdf`
- **Constraints:** headless yes · GPU none · network none · linux, macos, windows
- **Alternatives:** pandoc, latex
- **Verify:** PDF pages; render a page to PNG and view layout
- **License:** Apache-2.0 · **Docs:** https://typst.app/ · checked 2026-12-16
