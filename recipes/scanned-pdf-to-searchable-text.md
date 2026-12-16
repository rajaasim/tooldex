# Scanned PDF → searchable text

**Intent:** a scan must become searchable/extractable text.

**Tools:** `ocrmypdf` → `pymupdf` or `pdftotext`

1. Try extraction first — it may already have a text layer:
   `pdftotext in.pdf - | head` (empty output means scanned).
2. OCR: `ocrmypdf in.pdf out.pdf` (adds a text layer, keeps the page image).
3. Extract: `pdftotext out.pdf out.txt`, or PyMuPDF per page when layout
   matters.
4. **Verify:** page count unchanged; extracted text contains known words from
   page 1; spot-check numbers/dates against the scan — OCR errors hide there.
