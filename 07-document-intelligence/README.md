# Document Intelligence Extractor

Extracts a few invoice fields from plain text using explicit regular expressions and returns whether each field was found.

**Stack:** Python 3.10+

## Run
```bash
python extract.py
```

## Design notes
This is a deterministic baseline, not an OCR system or a general invoice parser. Add PDF/image text extraction, locale-aware dates and currencies, schema validation, confidence calibration, human review and a test corpus before using it for business documents.
