from PyPDF2 import PdfMerger

# -------- List of PDF files to merge --------
pdf_files = [
    "pdf1.pdf",
    "pdf2.pdf"
   
]

# -------- Output PDF --------
output_pdf = "merged.pdf"

merger = PdfMerger()

# -------- Merge PDFs --------
for pdf in pdf_files:
    try:
        merger.append(pdf)
        print(f"pdf's Added successfully: {pdf}")
    except FileNotFoundError:
        print(f" File not found: {pdf}")

# -------- Save merged PDF --------
merger.write(output_pdf)
merger.close()

print(" PDFs merged successfully into", output_pdf)
