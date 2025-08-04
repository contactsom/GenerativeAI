# usecases/file_extraction_usecase.py

import PyPDF2

def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a PDF file.
    Args:
        uploaded_file (UploadedFile): The uploaded PDF file from Streamlit
    Returns:
        str: Extracted text or an error message
    """
    try:
        reader = PyPDF2.PdfReader(uploaded_file)
        return "\n".join(
            page.extract_text() for page in reader.pages if page.extract_text()
        )
    except Exception as e:
        return f"❌ Error reading PDF: {str(e)}"

def extract_text_from_txt(uploaded_file):
    """
    Extracts text from a TXT file.
    Args:
        uploaded_file (UploadedFile): The uploaded TXT file from Streamlit
    Returns:
        str: Extracted text or an error message
    """
    try:
        return uploaded_file.read().decode("utf-8")
    except Exception as e:
        return f"❌ Error reading TXT file: {str(e)}"
