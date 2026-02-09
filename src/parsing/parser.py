"""
Resume Parser - Extracts text and structure from resume files
Phase 2: Enhanced parsing with better section detection and text cleaning
"""

import io
import re
from typing import Dict, List, Optional
from pathlib import Path

try:
    import PyPDF2
    from docx import Document
    import pdfplumber
except ImportError:
    PyPDF2 = None
    Document = None
    pdfplumber = None


class ResumeParser:
    """
    Parses resume files (PDF/DOCX) and extracts structured content.
    
    Phase 2: Basic text extraction
    Phase 2+: Section identification (Skills, Experience, Education, etc.)
    """
    
    def __init__(self):
        """Initialize the parser"""
        self.supported_formats = ['.pdf', '.docx']
        
        # Enhanced section keywords for better detection
        self.section_patterns = {
            'summary': [
                r'summary', r'professional summary', r'executive summary',
                r'profile', r'professional profile', r'objective',
                r'career objective', r'about me', r'overview'
            ],
            'experience': [
                r'experience', r'work experience', r'employment',
                r'professional experience', r'employment history',
                r'work history', r'career history', r'positions held'
            ],
            'education': [
                r'education', r'academic background', r'qualifications',
                r'academic qualifications', r'degrees', r'certifications',
                r'university', r'college', r'coursework'
            ],
            'skills': [
                r'skills', r'technical skills', r'core competencies',
                r'competencies', r'proficiencies', r'expertise',
                r'technical expertise', r'technologies', r'tools'
            ],
            'projects': [
                r'projects', r'key projects', r'notable projects',
                r'project experience', r'portfolio', r'selected projects',
                r'personal projects', r'side projects'
            ],
            'certifications': [
                r'certifications', r'certificates', r'licenses',
                r'professional certifications', r'credentials'
            ],
            'achievements': [
                r'achievements', r'accomplishments', r'awards',
                r'honors', r'recognition', r'publications'
            ]
        }
    
    def parse(self, file_content: bytes, filename: str) -> Dict:
        """
        Parse resume file and extract content.
        
        Args:
            file_content: Raw file bytes
            filename: Original filename
            
        Returns:
            Dictionary with parsed resume data:
            {
                'text': str,
                'sections': Dict[str, str],
                'metadata': Dict
            }
            
        Raises:
            ValueError: If file format is unsupported
            ImportError: If required libraries are missing
            Exception: For parsing errors
        """
        if not file_content:
            raise ValueError("File content is empty")
        
        file_ext = Path(filename).suffix.lower()
        
        if file_ext not in self.supported_formats:
            raise ValueError(f"Unsupported file format: {file_ext}. Supported formats: {', '.join(self.supported_formats)}")
        
        # Check dependencies before parsing
        if file_ext == '.pdf':
            if PyPDF2 is None and pdfplumber is None:
                raise ImportError(
                    "PDF parsing libraries are not installed. "
                    "Please install PyPDF2 and/or pdfplumber: "
                    "pip install PyPDF2 pdfplumber"
                )
        elif file_ext == '.docx':
            if Document is None:
                raise ImportError(
                    "python-docx is required for DOCX parsing. "
                    "Install with: pip install python-docx"
                )
        
        try:
            if file_ext == '.pdf':
                return self._parse_pdf(file_content)
            elif file_ext == '.docx':
                return self._parse_docx(file_content)
        except ImportError as e:
            # Re-raise ImportError as-is with clear message
            raise e
        except Exception as e:
            raise Exception(f"Error parsing {file_ext} file: {str(e)}")
    
    def _parse_pdf(self, content: bytes) -> Dict:
        """Extract text from PDF file with enhanced parsing"""
        if PyPDF2 is None:
            raise ImportError("PyPDF2 is required for PDF parsing. Install with: pip install PyPDF2")
        
        text_parts = []
        pdf_file = io.BytesIO(content)
        
        # Try pdfplumber first (better text extraction)
        if pdfplumber is not None:
            try:
                with pdfplumber.open(pdf_file) as pdf:
                    for page in pdf.pages:
                        text = page.extract_text()
                        if text:
                            text_parts.append(text)
            except Exception:
                # Fallback to PyPDF2
                pdf_file.seek(0)
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                for page in pdf_reader.pages:
                    text = page.extract_text()
                    if text:
                        text_parts.append(text)
        else:
            # Use PyPDF2
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            for page in pdf_reader.pages:
                text = page.extract_text()
                if text:
                    text_parts.append(text)
        
        full_text = "\n\n".join(text_parts)
        cleaned_text = self._clean_text(full_text)
        
        return {
            'text': cleaned_text,
            'sections': self._identify_sections(cleaned_text),
            'metadata': {
                'format': 'pdf',
                'page_count': len(text_parts),
                'word_count': len(cleaned_text.split())
            }
        }
    
    def _parse_docx(self, content: bytes) -> Dict:
        """Extract text from DOCX file with enhanced parsing"""
        if Document is None:
            raise ImportError(
                "python-docx is required for DOCX parsing. "
                "Install with: pip install python-docx"
            )
        
        doc_file = io.BytesIO(content)
        doc = Document(doc_file)
        
        text_parts = []
        for paragraph in doc.paragraphs:
            text = paragraph.text.strip()
            if text:
                text_parts.append(text)
        
        # Also extract from tables (resumes often use tables)
        for table in doc.tables:
            for row in table.rows:
                row_text = []
                for cell in row.cells:
                    cell_text = cell.text.strip()
                    if cell_text:
                        row_text.append(cell_text)
                if row_text:
                    text_parts.append(' | '.join(row_text))
        
        full_text = "\n\n".join(text_parts)
        cleaned_text = self._clean_text(full_text)
        
        return {
            'text': cleaned_text,
            'sections': self._identify_sections(cleaned_text),
            'metadata': {
                'format': 'docx',
                'paragraph_count': len(text_parts),
                'word_count': len(cleaned_text.split())
            }
        }
    
    def _clean_text(self, text: str) -> str:
        """
        Clean and normalize extracted text.
        
        Args:
            text: Raw extracted text
            
        Returns:
            Cleaned text
        """
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters that might interfere
        text = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f-\x9f]', '', text)
        
        # Normalize line breaks
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Remove leading/trailing whitespace from each line
        lines = [line.strip() for line in text.split('\n')]
        text = '\n'.join([line for line in lines if line])
        
        return text.strip()
    
    def _identify_sections(self, text: str) -> Dict[str, str]:
        """
        Identify resume sections using enhanced pattern matching.
        
        Args:
            text: Cleaned resume text
            
        Returns:
            Dictionary mapping section names to their content
        """
        sections = {}
        lines = text.split('\n')
        current_section = None
        current_content = []
        
        for i, line in enumerate(lines):
            line_stripped = line.strip()
            if not line_stripped:
                if current_section:
                    current_content.append('')
                continue
            
            line_lower = line_stripped.lower()
            
            # Check if line matches a section header pattern
            found_section = None
            for section_name, patterns in self.section_patterns.items():
                for pattern in patterns:
                    # Match pattern at start of line (case insensitive)
                    if re.match(pattern, line_lower, re.IGNORECASE):
                        # Additional check: section headers are usually short and may have separators
                        if len(line_stripped) < 60 or ':' in line_stripped or '|' in line_stripped:
                            found_section = section_name
                            break
                if found_section:
                    break
            
            if found_section:
                # Save previous section
                if current_section and current_content:
                    sections[current_section] = '\n'.join(current_content).strip()
                
                # Start new section
                current_section = found_section
                current_content = []
            elif current_section:
                # Check if this might be a new section (empty line followed by potential header)
                if i > 0 and not lines[i-1].strip() and len(line_stripped) < 40:
                    # Might be a new section, but continue current for now
                    pass
                current_content.append(line_stripped)
            else:
                # Content before any section identified - likely summary or header
                if not current_section:
                    # Check if it looks like a name/contact info (skip)
                    if not self._is_contact_info(line_stripped):
                        if 'summary' not in sections:
                            sections['summary'] = line_stripped
                        else:
                            sections['summary'] += '\n' + line_stripped
        
        # Save last section
        if current_section and current_content:
            sections[current_section] = '\n'.join(current_content).strip()
        
        return sections
    
    def _is_contact_info(self, line: str) -> bool:
        """Check if a line looks like contact information"""
        # Email pattern
        if re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', line):
            return True
        
        # Phone pattern
        if re.search(r'[\d\s\-\(\)\+]{10,}', line):
            return True
        
        # URL pattern
        if re.search(r'https?://|www\.', line, re.IGNORECASE):
            return True
        
        # LinkedIn/GitHub pattern
        if re.search(r'linkedin|github|portfolio', line, re.IGNORECASE):
            return True
        
        return False
