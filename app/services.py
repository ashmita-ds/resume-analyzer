import fitz
def extract_text(pdf_bytes):
    #Extract text from a PDF file
    #Args: pdf_butes(bytes): The uploaded PDF file in bytes
    #Returns: str: The extracted text from all pages of the PDF.
    pdf=fitz.open(stream=pdf_bytes, filetype="pdf")
    text_list=[]
    for page in pdf:
        data=page.get_text()
        text_list.append(data)
    full_text = "\n\n".join(text_list)
    return full_text