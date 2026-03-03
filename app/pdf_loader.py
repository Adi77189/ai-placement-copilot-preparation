# Load and Extract pdf text
from pypdf import PdfReader

def load_pdf(file_path:str) -> str:
    reader=PdfReader(file_path)
    text=""

    for page in reader.pages:
        if page.extract_text():
            text +=page.extract_text()
    
    return text