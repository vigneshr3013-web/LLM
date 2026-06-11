from pypdf import PdfReader

reader = PdfReader("SBI-Midcap-Fund-Factsheet.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

with open("factsheet.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Text saved successfully!")