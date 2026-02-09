"""
ATS Scorer - Calculates resume ATS compatibility scores
"""

from typing import Dict, List, Optional
import json
from pathlib import Path


class ATSScorer:
    """
    Calculates ATS scores based on:
    - Keyword matching
    - Section completeness
    - Formatting checks
    - Role-specific requirements
    """
    
    def __init__(self, role_profile_path: Optional[str] = None):
        """
        Initialize scorer with role profile.
        
        Args:
            role_profile_path: Path to role profile JSON (optional)
        """
        self.role_profile = None
        if role_profile_path:
            self.load_role_profile(role_profile_path)
    
    def load_role_profile(self, profile_path: str):
        """Load role-specific ATS profile from JSON"""
        with open(profile_path, 'r', encoding='utf-8') as f:
            self.role_profile = json.load(f)
    
    def score(self, resume_data: Dict, role_name: Optional[str] = None) -> Dict:
        """
        Calculate ATS score for resume.
        
        Args:
            resume_data: Parsed resume data from ResumeParser
            role_name: Optional role name for role-specific scoring
        
        Returns:
            Dictionary with scores:
            {
                'overall_score': float (0-100),
                'section_scores': Dict[str, float],
                'missing_keywords': List[str],
                'found_keywords': List[str],
                'details': Dict
            }
        """
        resume_text = resume_data.get('text', '').lower()
        sections = resume_data.get('sections', {})
        
        # Load role profile if specified
        if role_name and role_name != "General ATS Check":
            profile = self._load_role_profile(role_name)
        else:
            profile = self._get_default_profile()
        
        # Calculate section scores
        section_scores = {}
        
        # Skills score
        skills_score = self._score_skills(
            sections.get('skills', ''),
            resume_text,
            profile.get('required_skills', [])
        )
        section_scores['skills'] = skills_score
        
        # Experience score
        experience_score = self._score_experience(
            sections.get('experience', ''),
            resume_text,
            profile.get('required_keywords', [])
        )
        section_scores['experience'] = experience_score
        
        # Education score
        education_score = self._score_education(
            sections.get('education', ''),
            resume_text
        )
        section_scores['education'] = education_score
        
        # Projects score
        projects_score = self._score_projects(
            sections.get('projects', ''),
            resume_text
        )
        section_scores['projects'] = projects_score
        
        # Formatting score
        formatting_score = self._score_formatting(resume_text)
        section_scores['formatting'] = formatting_score
        
        # Calculate overall score (weighted average)
        weights = {
            'skills': 0.25,
            'experience': 0.30,
            'education': 0.15,
            'projects': 0.15,
            'formatting': 0.15
        }
        
        overall_score = sum(
            section_scores[section] * weights.get(section, 0)
            for section in section_scores
        )
        
        # Find missing keywords
        missing_keywords = self._find_missing_keywords(
            resume_text,
            profile.get('required_keywords', [])
        )
        
        # Find found keywords
        found_keywords = self._find_found_keywords(
            resume_text,
            profile.get('required_keywords', [])
        )
        
        return {
            'overall_score': round(overall_score, 2),
            'section_scores': section_scores,
            'missing_keywords': missing_keywords,
            'found_keywords': found_keywords,
            'role_checked': role_name or "General ATS",
            'details': {
                'total_keywords_checked': len(profile.get('required_keywords', [])),
                'keywords_found': len(found_keywords),
                'keywords_missing': len(missing_keywords)
            }
        }
    
    def _load_role_profile(self, role_name: str) -> Dict:
        """Load role profile from data/role_profiles/"""
        # Use RoleLoader to find the correct file
        try:
            from .role_loader import RoleLoader
            loader = RoleLoader()
            profile_path = loader.get_role_file_path(role_name)
            
            if profile_path and profile_path.exists():
                with open(profile_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            # Fallback to old method
            profile_path = Path(__file__).parent.parent.parent / 'data' / 'role_profiles' / f'{role_name.lower().replace(" ", "_")}.json'
            
            if profile_path.exists():
                with open(profile_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        
        return self._get_default_profile()
    
    def _get_default_profile(self) -> Dict:
        """Get default ATS profile for general checks"""
        return {
            'required_skills': [],
            'required_keywords': [],
            'section_weights': {}
        }
    
    def _score_skills(self, skills_section: str, full_text: str, required_skills: List[str]) -> float:
        """Score skills section (0-100)"""
        if not required_skills:
            # General check: just verify skills section exists
            return 50.0 if skills_section else 0.0
        
        skills_text = (skills_section + " " + full_text).lower()
        found_count = sum(1 for skill in required_skills if skill.lower() in skills_text)
        
        if not required_skills:
            return 50.0
        
        return min(100.0, (found_count / len(required_skills)) * 100)
    
    def _score_experience(self, experience_section: str, full_text: str, keywords: List[str]) -> float:
        """Score experience section (0-100)"""
        exp_text = (experience_section + " " + full_text).lower()
        
        if not experience_section:
            return 0.0
        
        # Check for quantified achievements (numbers)
        has_numbers = any(char.isdigit() for char in experience_section)
        
        # Check keyword matches
        keyword_matches = sum(1 for kw in keywords if kw.lower() in exp_text) if keywords else 0
        
        base_score = 40.0 if experience_section else 0.0
        number_bonus = 20.0 if has_numbers else 0.0
        keyword_bonus = min(40.0, (keyword_matches / max(len(keywords), 1)) * 40) if keywords else 0.0
        
        return min(100.0, base_score + number_bonus + keyword_bonus)
    
    def _score_education(self, education_section: str, full_text: str) -> float:
        """Score education section (0-100)"""
        if not education_section:
            return 0.0
        
        # Check for degree keywords
        degree_keywords = ['bachelor', 'master', 'phd', 'degree', 'university', 'college']
        has_degree = any(kw in education_section.lower() for kw in degree_keywords)
        
        return 80.0 if has_degree else 40.0
    
    def _score_projects(self, projects_section: str, full_text: str) -> float:
        """Score projects section (0-100)"""
        if not projects_section:
            return 0.0
        
        # Check for project indicators
        project_indicators = ['github', 'project', 'built', 'developed', 'created']
        has_indicators = sum(1 for ind in project_indicators if ind in projects_section.lower())
        
        return min(100.0, (has_indicators / len(project_indicators)) * 100)
    
    def _score_formatting(self, resume_text: str) -> float:
        """Score formatting (0-100)"""
        score = 50.0  # Base score
        
        # Check for common formatting issues
        if '\t' in resume_text:
            score -= 10  # Tabs are bad
        
        if resume_text.count('\n\n\n') > 5:
            score -= 10  # Too many blank lines
        
        # Check for proper structure
        if len(resume_text.split('\n')) > 20:
            score += 20  # Good length
        
        return max(0.0, min(100.0, score))
    
    def _find_missing_keywords(self, resume_text: str, required_keywords: List[str]) -> List[str]:
        """Find keywords that are missing from resume"""
        resume_lower = resume_text.lower()
        return [kw for kw in required_keywords if kw.lower() not in resume_lower]
    
    def _find_found_keywords(self, resume_text: str, required_keywords: List[str]) -> List[str]:
        """Find keywords that are present in resume"""
        resume_lower = resume_text.lower()
        return [kw for kw in required_keywords if kw.lower() in resume_lower]
