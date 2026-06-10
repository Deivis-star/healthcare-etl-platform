import pdfplumber

pdf_path = r"c:\Users\USUARIO\Downloads\healthcare-etl-platform(1)\healthcare-etl-platform\Reto Técnico Analitica Datos Desarrollo FullStack.pdf"

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, 1):
        print(f"\n{'='*80}")
        print(f"PAGE {page_num}")
        print(f"{'='*80}\n")
        text = page.extract_text()
        print(text)
