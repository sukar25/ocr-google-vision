import sys
from pathlib import Path

from google.cloud import vision


def extract_text(path: str) -> str:
    client = vision.ImageAnnotatorClient()
    image = vision.Image(content=Path(path).read_bytes())
    response = client.document_text_detection(image=image)
    if response.error.message:
        raise RuntimeError(response.error.message)
    return response.full_text_annotation.text


if __name__ == "__main__":
    text = extract_text(sys.argv[1] if len(sys.argv) > 1 else "facture.jpg")
    print(text)
    Path("resultat_ocr.txt").write_text(text, encoding="utf-8")
