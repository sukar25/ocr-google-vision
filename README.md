# OCR with Google Cloud Vision

A small Python script that extracts the text from a document image (for example an invoice) using Document Text Detection.

> **Status:** code written during training, **not run against the API**, because enabling it requires a billing account with a credit card.

## Setup
1. Create a Google Cloud project, enable billing and the Cloud Vision API.
2. Create a service account and download its JSON key. Keep it outside the repository.
3. Install and run:
```bash
pip install -r requirements.txt
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\GoogleCloud\credentials.json"   # PowerShell
python ocr_google.py facture.jpg
```
The text is printed and saved to `resultat_ocr.txt`.

## Credits
Built during the AI tools for web developers training (December 2026).
