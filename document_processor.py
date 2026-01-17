# pip install pdfplumber
# pip install python-docx

import pdfplumber
import os
import docx
import google.generative as genai

class DocumentProcessor:
    """process all supported documents types(.pdf, .docx, ,txt)"""

    def __init__(self):
        self.supported_formats = ['.pdf', '.docx', '.txt']

    def load_pdf_file(self, file_path):
        """Load and extract text from a PDF file."""
        try:
            with pdfplumber.open(file_path) as pdf:
                text = ""

                for page in pdf.pages:
                    text += page.extract_text() + "\n"
            return text
        except Exception as e:
            print(f"Error loading PDF file: {e}")
            return None
        
        """Load and extract text from a DOCX file."""
    def load_docx_file(self, file_path):
        try:
            doc = docx.Document(file_path)
            text = ""

            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            print(f"Error loading DOCX file: {e}")
            return None
        
        """load and extract text from a TXT file."""
    def load_txt_file(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
                return text
        except Exception as e:
            print(f"Error loading TXT file: {e}")
            return None
        
        def chunk_text(self, text, chunk_size, overlap):
            """Chunk text into smaller segments."""
            chunks = []
            for i in range(0, len(text), chunk_size, overlap):
                chunk = text[i:i + chunk_size]
                chunks.append(chunk.strip())

            return chunks

        def preprocess_text(self, text):
            """Preprocess text (e.g., lowercasing, removing special characters)."""
            text = text.lower()
            text = text.replace('\n', ' ')
            return text

        def postprocess_text(self, text):
            """Postprocess text (e.g., correcting formatting)."""
            text = text.strip()
            return text
        
class RAGSystem:
    """A simple Retrieval-Augmented Generation (RAG) system."""

    def __init__(self, document_processor):
        self.document_processor = DocumentProcessor()

        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.llm = genai.GenerativeModel('gemini-1.5.flash')
        
        

if __name__ == "__main__":
    processor = DocumentProcessor()
    # text = processor.load_txt_file(r"C:legal_docs\sample.txt")
    # text = processor.load_pdf_file(r"C:legal_docs\NUC Freedom-Of-Information-Act 2011.pdf")
    # text = processor.load_docx_file(r"C:legal_docs\sample.docx")
    text = processor.load_text_file("legal_docs\NUC Freedom-Of-Information-Act 2011.pdftxt")
    print(text)


