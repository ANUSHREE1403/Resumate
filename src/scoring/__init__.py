"""
ATS Scoring Logic
Calculates ATS scores based on keywords, formatting, and role requirements
"""

from .scorer import ATSScorer
from .role_loader import RoleLoader

__all__ = ['ATSScorer', 'RoleLoader']
