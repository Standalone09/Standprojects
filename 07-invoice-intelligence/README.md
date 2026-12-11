# Invoice Intelligence

A runnable invoice-field extraction and review application with a browser interface, JSON API, confidence indicators and persistent review queue.

## Run
`python3 app.py` → http://localhost:3007 (Python 3.11+, standard library only).

## Workflow
1. Paste OCR text from an invoice.
2. Extract invoice number, date, vendor, total and tax ID.
3. Inspect per-field confidence and missing fields.
4. Records are saved in `invoices.json` and listed in the review view.

## API
- `POST /api/extract` JSON: `{"text":"Invoice No: INV-123 ..."}`
- `GET /api/invoices`
- `GET /health`

## Scope and next steps
This project handles text after OCR; it does not claim to perform OCR or parse binary PDF files. Production evolution: OCR ingestion, vendor-specific schemas, currency normalization, duplicate detection, human corrections, access control and evaluation against labeled invoices.
