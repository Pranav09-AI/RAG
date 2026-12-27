from pypdf import PdfReader

reader = PdfReader("backend/uploads/notes.pdf")

for index, page in enumerate(reader.pages):
    print(f"Page: {index+1}")
    print(page.extract_text())