"""
Phase 2 Tests for Resume Parser
"""

import pytest
from src.parsing.parser import ResumeParser


def test_parser_initialization():
    """Test parser initialization"""
    parser = ResumeParser()
    assert parser.supported_formats == ['.pdf', '.docx']
    assert len(parser.section_patterns) > 0


def test_text_cleaning():
    """Test text cleaning functionality"""
    parser = ResumeParser()
    
    # Test excessive whitespace removal
    dirty_text = "Hello    world\n\n\nTest"
    cleaned = parser._clean_text(dirty_text)
    assert '\n\n\n' not in cleaned
    
    # Test special character removal
    dirty_text = "Hello\x00world"
    cleaned = parser._clean_text(dirty_text)
    assert '\x00' not in cleaned


def test_contact_info_detection():
    """Test contact info detection"""
    parser = ResumeParser()
    
    assert parser._is_contact_info("email@example.com") == True
    assert parser._is_contact_info("+1 (555) 123-4567") == True
    assert parser._is_contact_info("https://linkedin.com/in/user") == True
    assert parser._is_contact_info("Software Engineer with 5 years experience") == False


def test_section_identification():
    """Test section identification"""
    parser = ResumeParser()
    
    sample_text = """
    John Doe
    email@example.com
    
    PROFESSIONAL SUMMARY
    Experienced software engineer...
    
    WORK EXPERIENCE
    Software Engineer at Company X
    - Developed applications
    
    EDUCATION
    Bachelor's in Computer Science
    
    TECHNICAL SKILLS
    Python, Java, SQL
    """
    
    sections = parser._identify_sections(sample_text)
    
    # Should identify at least some sections
    assert len(sections) > 0
    assert 'experience' in sections or 'education' in sections or 'skills' in sections


def test_empty_file():
    """Test handling of empty file"""
    parser = ResumeParser()
    
    with pytest.raises(ValueError):
        parser.parse(b'', 'test.pdf')


def test_unsupported_format():
    """Test handling of unsupported format"""
    parser = ResumeParser()
    
    with pytest.raises(ValueError):
        parser.parse(b'content', 'test.txt')
