"""
Tests for Resume Parser
"""

import pytest
from src.parsing.parser import ResumeParser


def test_parser_initialization():
    """Test parser initialization"""
    parser = ResumeParser()
    assert parser.supported_formats == ['.pdf', '.docx']


# TODO: Add more tests as implementation progresses
