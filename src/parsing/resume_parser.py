import io
import docx
import PyPDF2
from pathlib import Path

def extract_text_from_pdf(file_input) -> str:
    """Extracts text from a PDF file path or file-like object."""
    text = ""
    reader = PyPDF2.PdfReader(file_input)
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

def extract_text_from_docx(file_input) -> str:
    """Extracts text from a DOCX file path or file-like object."""
    doc = docx.Document(file_input)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text

def extract_text_from_txt(file_input) -> str:
    """Extracts text from a TXT file path or file-like object."""
    if hasattr(file_input, "read"):
        content = file_input.read()
        if isinstance(content, bytes):
            return content.decode("utf-8", errors="ignore")
        return str(content)
    else:
        with open(file_input, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

def parse_resume(file_input, file_extension: str) -> str:
    """
    Parses an uploaded resume file and returns the extracted raw text.
    
    Args:
        file_input: A file-like object (from Streamlit) or a file path (string/Path).
        file_extension: The extension of the file (e.g. '.pdf', '.docx', '.txt').
        
    Returns:
        The extracted raw text string.
    """
    ext = file_extension.lower().strip()
    if ext == ".pdf":
        return extract_text_from_pdf(file_input)
    elif ext in (".docx", ".doc"):
        return extract_text_from_docx(file_input)
    elif ext == ".txt":
        return extract_text_from_txt(file_input)
    else:
        raise ValueError(f"Unsupported file format: {file_extension}")
