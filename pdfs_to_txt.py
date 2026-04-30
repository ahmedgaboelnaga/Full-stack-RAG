from pypdf import PdfReader
from backend.constants import DATA_PATH
from pathlib import Path


def extract_text_from_pdf(path: Path) -> str:
    reader = PdfReader(path)

    all_text = """"""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            all_text += text
    return all_text


def export_text_to_file(text: str, output_path: Path) -> None:
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    pdf_path = DATA_PATH / "pdf"
    output_path = DATA_PATH / "txt"

    for pdf_file in pdf_path.glob("*.pdf"):
        text = extract_text_from_pdf(pdf_file)
        output_file = output_path / f"{pdf_file.stem}.txt"
        export_text_to_file(text, output_file)
        print(f"Extracted text from {pdf_file} and saved to {output_file}")
