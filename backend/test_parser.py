from rag.parser import DocumentParser

filepath = "uploads/WAEC_Practical_Chemistry_Full_Pack.pdf"

text = DocumentParser.extract_text(filepath)

print("=" * 60)
print("TEXT EXTRACTED SUCCESSFULLY")
print("=" * 60)

print(text[:2000])