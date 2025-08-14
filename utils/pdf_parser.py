import PyPDF2
import os
import re
from typing import Optional

class PDFParser:
    """Free PDF parser using PyPDF2"""
    
    def __init__(self):
        self.supported_extensions = ['.pdf']
    
    def parse_pdf(self, file_path: str) -> str:
        """
        Parse PDF file and extract text content
        
        Args:
            file_path (str): Path to the PDF file
            
        Returns:
            str: Extracted text content
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"PDF file not found: {file_path}")
        
        if not file_path.lower().endswith('.pdf'):
            raise ValueError("File must be a PDF")
        
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                if len(pdf_reader.pages) == 0:
                    raise ValueError("PDF file is empty or corrupted")
                
                text_content = []
                
                for page_num, page in enumerate(pdf_reader.pages):
                    try:
                        page_text = page.extract_text()
                        if page_text.strip():
                            text_content.append(page_text)
                    except Exception as e:
                        print(f"Warning: Could not extract text from page {page_num + 1}: {str(e)}")
                        continue
                
                if not text_content:
                    raise ValueError("No text content could be extracted from the PDF")
                
                # Combine all pages and clean up the text
                full_text = '\n\n'.join(text_content)
                cleaned_text = self._clean_text(full_text)
                
                return cleaned_text
                
        except Exception as e:
            raise Exception(f"Error parsing PDF: {str(e)}")
    
    def _clean_text(self, text: str) -> str:
        """
        Clean and format extracted text
        
        Args:
            text (str): Raw extracted text
            
        Returns:
            str: Cleaned text
        """
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove page numbers and headers/footers
        text = re.sub(r'\b\d+\s*$', '', text, flags=re.MULTILINE)
        
        # Remove special characters that might be artifacts
        text = re.sub(r'[^\w\s\.\,\!\?\;\:\-\(\)\[\]\{\}\"\']', ' ', text)
        
        # Clean up multiple spaces
        text = re.sub(r' +', ' ', text)
        
        # Remove empty lines
        text = re.sub(r'\n\s*\n', '\n\n', text)
        
        return text.strip()
    
    def get_pdf_info(self, file_path: str) -> dict:
        """
        Get basic information about the PDF file
        
        Args:
            file_path (str): Path to the PDF file
            
        Returns:
            dict: PDF information
        """
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                info = {
                    'num_pages': len(pdf_reader.pages),
                    'file_size': os.path.getsize(file_path),
                    'title': pdf_reader.metadata.get('/Title', 'Unknown'),
                    'author': pdf_reader.metadata.get('/Author', 'Unknown'),
                    'subject': pdf_reader.metadata.get('/Subject', 'Unknown'),
                }
                
                return info
                
        except Exception as e:
            raise Exception(f"Error getting PDF info: {str(e)}")
    
    def extract_text_by_pages(self, file_path: str, start_page: int = 1, end_page: Optional[int] = None) -> dict:
        """
        Extract text from specific pages
        
        Args:
            file_path (str): Path to the PDF file
            start_page (int): Starting page number (1-indexed)
            end_page (int, optional): Ending page number (1-indexed)
            
        Returns:
            dict: Dictionary with page numbers as keys and text as values
        """
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                if end_page is None:
                    end_page = len(pdf_reader.pages)
                
                # Validate page numbers
                if start_page < 1 or end_page > len(pdf_reader.pages):
                    raise ValueError(f"Invalid page range. PDF has {len(pdf_reader.pages)} pages")
                
                pages_text = {}
                
                for page_num in range(start_page - 1, end_page):
                    try:
                        page_text = pdf_reader.pages[page_num].extract_text()
                        if page_text.strip():
                            pages_text[page_num + 1] = self._clean_text(page_text)
                    except Exception as e:
                        print(f"Warning: Could not extract text from page {page_num + 1}: {str(e)}")
                        continue
                
                return pages_text
                
        except Exception as e:
            raise Exception(f"Error extracting text by pages: {str(e)}")
