
import fitz
import os
import subprocess
import tempfile

from pathlib import Path
from docx import Document
from pptx import Presentation


def extract_pdf(file_path):
    """Extract text from a PDF file."""

    text = []

    with fitz.open(file_path) as pdf:
        for page in pdf:
            page_text = page.get_text()
            if page_text.strip():
                text.append(page_text)

    return "\n".join(text)


def extract_docx(file_path):
    """Extract text from a DOCX file, including tables."""

    doc = Document(file_path)
    text = []

    # Extract paragraphs
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text)

    # Extract tables
    for table in doc.tables:
        for row in table.rows:
            row_text = [
                cell.text.strip() for cell in row.cells
                if cell.text.strip()
            ]
            if row_text:
                text.append(" | ".join(row_text))

    return "\n".join(text)


def extract_pptx(file_path):
    """Extract text from every slide in a PPTX file."""

    presentation = Presentation(file_path)
    text = []

    for slide_number, slide in enumerate(presentation.slides, start=1):
        text.append(f"Slide {slide_number}")

        for shape in slide.shapes:
            if shape.has_text_frame:
                if shape.text.strip():
                    text.append(shape.text)

            if shape.has_table:
                for row in shape.table.rows:
                    row_text = [
                        cell.text.strip() for cell in row.cells
                        if cell.text.strip()
                    ]
                    if row_text:
                        text.append(" | ".join(row_text))

    return "\n".join(text)


def convert_legacy_file(file_path):
    """Convert old DOC/PPT files to DOCX/PPTX using LibreOffice."""

    output_dir = tempfile.mkdtemp()

    subprocess.run(
        [
            "soffice",
            "--headless",
            "--convert-to",
            "docx" if Path(file_path).suffix.lower() == ".doc" else "pptx",
            "--outdir",
            output_dir,
            str(file_path)
        ],
        check=True,
        capture_output=True,
        text=True
    )

    converted_path = Path(output_dir) / (
        Path(file_path).stem +
        (".docx" if Path(file_path).suffix.lower() == ".doc" else ".pptx")
    )

    if not converted_path.exists():
        raise ValueError("File conversion failed.")

    return str(converted_path), output_dir


def extract_text(file_path):
    """Main function: detect file type and extract its text."""

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        text = extract_pdf(file_path)

    elif extension == ".docx":
        text = extract_docx(file_path)

    elif extension == ".pptx":
        text = extract_pptx(file_path)

    elif extension in {".doc", ".ppt"}:
        converted_path, output_dir = convert_legacy_file(file_path)

        try:
            if extension == ".doc":
                text = extract_docx(converted_path)
            else:
                text = extract_pptx(converted_path)
        finally:
            import shutil
            shutil.rmtree(output_dir, ignore_errors=True)

    else:
        raise ValueError("Unsupported file format.")

    if not text.strip():
        raise ValueError(
            "No readable text found. The file may be empty or image-based."
        )

    return text
