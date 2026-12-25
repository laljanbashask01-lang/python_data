from PyPDF2 import PdfReader, PdfWriter

# Read the PDF
pdf_read = PdfReader('Data Science Roadmap.pdf')

# Create a writer
pdf_out = PdfWriter()

# Example: copy all pages
for page in pdf_read.pages:
    pdf_out.add_page(page)

# Save to a new file
with open('output.pdf', 'wb') as f:
    pdf_out.write(f)
pwd='Basha@123'
pdf_out.encrypt(pwd)