import fitz  # PyMuPDF
from docx import Document
import os


def extract_text(filepath):

    extension = os.path.splitext(filepath)[1].lower()

    # ---------------- PDF ----------------

    if extension == ".pdf":

        document = fitz.open(filepath)

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text

    # ---------------- DOCX ----------------

    elif extension == ".docx":

        document = Document(filepath)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    # ---------------- TXT ----------------

    elif extension == ".txt":

        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()

    else:

        return ""