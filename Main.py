from pypdf import PdfWriter
Writer = PdfWriter()

pdfs = []

n = int(input("Enter the number of PDF files to merge: "))

for i in range(n):
    pdf_file = input(f"Enter the path/name for PDF file {i+1}: ")
    pdfs.append(pdf_file)    # stores the PDF file paths/names in a list

for pdf in pdfs:
    Writer.append(pdf)
    
Writer.write("merged.pdf")
Writer.close()
