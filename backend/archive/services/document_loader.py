"""
========================================================
Project     : Local LLM Studio
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

Universal Document Text Extraction Pipeline (PDF Specialization)
========================================================
"""
import os
import json
import csv
from pypdf import PdfReader

class DocumentLoader:
    @staticmethod
    def extract_text(file_path: str) -> str:
        """
        Dynamically extracts structural text content from any uploaded file format.
        Specialized extraction engine included for PDF structures.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Target path does not exist: {file_path}")

        ext = os.path.splitext(file_path)[1].lower()
        
        try:
            # 🟥 SPECIALIZED ENGINE: Portable Document Format (.pdf)
            if ext == '.pdf':
                extracted_text = []
                reader = PdfReader(file_path)
                
                for page_num, page in enumerate(reader.pages):
                    text = page.extract_text()
                    if text:
                        extracted_text.append(text)
                
                full_pdf_text = "\n".join(extracted_text)
                
                # Validation fallback if PDF consists purely of flat scanned images
                if not full_pdf_text.strip():
                    return f"[Scanned Content Warning]: '{os.path.basename(file_path)}' appears to contain only images. Text could not be extracted via standard offline text maps."
                
                return full_pdf_text.strip()

            # 🟩 STRUCTURAL ENGINE: JSON Notation
            elif ext == '.json':
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    data = json.load(f)
                    return json.dumps(data, indent=2)

            # 🟩 STRUCTURAL ENGINE: Comma Separated Values (.csv)
            elif ext == '.csv':
                content = []
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    reader = csv.reader(f)
                    for row in reader:
                        content.append(" ".join(row))
                return "\n".join(content)

            # 🟨 UNIVERSAL FALLBACK ENGINE: Text, Markdown, Code Files, and Unknown Streams
            else:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    return f.read()

        except Exception as e:
            return f"[Extraction Failure]: Failed parsing structural file layers. Details: {str(e)}"

document_loader = DocumentLoader()