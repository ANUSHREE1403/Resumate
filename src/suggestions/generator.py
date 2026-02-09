"""
Suggestion Generator - Creates actionable feedback for resume improvement
"""

from typing import Dict, List
from ..scoring.scorer import ATSScorer


class SuggestionGenerator:
    """
    Generates suggestions based on ATS scores and analysis.
    
    Phase 6: Suggestion Engine implementation
    """
    
    def __init__(self):
        """Initialize suggestion generator"""
        pass
    
    def generate_suggestions(self, scoring_results: Dict, resume_data: Dict) -> Dict:
        """
        Generate comprehensive suggestions for resume improvement.
        
        Args:
            scoring_results: Results from ATSScorer.score()
            resume_data: Parsed resume data
        
        Returns:
            Dictionary with suggestions:
            {
                'missing_keywords': List[str],
                'bullet_suggestions': List[Dict],
                'structural_tips': List[str],
                'priority_actions': List[str]
            }
        """
        suggestions = {
            'missing_keywords': scoring_results.get('missing_keywords', []),
            'bullet_suggestions': self._generate_bullet_suggestions(scoring_results, resume_data),
            'structural_tips': self._generate_structural_tips(scoring_results, resume_data),
            'priority_actions': self._generate_priority_actions(scoring_results)
        }
        
        return suggestions
    
    def _generate_bullet_suggestions(
        self,
        scoring_results: Dict,
        resume_data: Dict
    ) -> List[Dict]:
        """Generate suggestions for improving bullet points"""
        suggestions = []
        experience_section = resume_data.get('sections', {}).get('experience', '')
        
        if not experience_section:
            suggestions.append({
                'type': 'missing_section',
                'section': 'Experience',
                'suggestion': 'Add a detailed Experience section with quantified achievements'
            })
            return suggestions
        
        # Check for quantified bullets
        bullets = [line.strip() for line in experience_section.split('\n') if line.strip() and len(line.strip()) > 20]
        
        for bullet in bullets[:3]:  # Analyze first 3 bullets
            has_number = any(char.isdigit() for char in bullet)
            has_action_verb = any(verb in bullet.lower() for verb in ['developed', 'built', 'created', 'improved', 'increased'])
            
            if not has_number:
                suggestions.append({
                    'type': 'add_metrics',
                    'original': bullet,
                    'suggestion': f"Add numbers: '{bullet}' → Consider adding metrics like percentages, dollar amounts, or quantities"
                })
            
            if not has_action_verb:
                suggestions.append({
                    'type': 'add_action_verb',
                    'original': bullet,
                    'suggestion': f"Start with action verb: '{bullet}' → Begin with verbs like 'Developed', 'Built', 'Improved'"
                })
        
        return suggestions
    
    def _generate_structural_tips(
        self,
        scoring_results: Dict,
        resume_data: Dict
    ) -> List[str]:
        """Generate structural improvement tips"""
        tips = []
        sections = resume_data.get('sections', {})
        section_scores = scoring_results.get('section_scores', {})
        
        # Check missing sections
        required_sections = ['skills', 'experience', 'education']
        for section in required_sections:
            if section not in sections:
                tips.append(f"Add a '{section.title()}' section to improve ATS compatibility")
        
        # Check low-scoring sections
        for section, score in section_scores.items():
            if score < 50:
                tips.append(f"Improve your '{section.title()}' section (current score: {score:.1f}/100)")
        
        # General tips
        if scoring_results.get('overall_score', 0) < 70:
            tips.append("Consider adding more role-specific keywords throughout your resume")
            tips.append("Ensure all sections are clearly labeled and easy to parse")
        
        return tips
    
    def _generate_priority_actions(self, scoring_results: Dict) -> List[str]:
        """Generate prioritized action items"""
        actions = []
        missing_keywords = scoring_results.get('missing_keywords', [])
        overall_score = scoring_results.get('overall_score', 0)
        
        if missing_keywords:
            actions.append(f"Add {min(3, len(missing_keywords))} missing keywords: {', '.join(missing_keywords[:3])}")
        
        if overall_score < 60:
            actions.append("Focus on improving quantified achievements in Experience section")
            actions.append("Add a Projects section showcasing relevant work")
        
        if overall_score < 80:
            actions.append("Review and strengthen Skills section with role-specific technologies")
        
        return actions[:5]  # Top 5 priority actions
