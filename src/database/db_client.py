"""
Database Client - Handles Supabase operations
"""

import os
from typing import Dict, List, Optional
from datetime import datetime

try:
    from supabase import create_client, Client
    SUPABASE_AVAILABLE = True
except ImportError:
    SUPABASE_AVAILABLE = False
    create_client = None
    Client = None


class DatabaseClient:
    """
    Manages database operations for Resumate.
    
    Phase 7: Database Integration
    """
    
    def __init__(self):
        """Initialize Supabase client"""
        if not SUPABASE_AVAILABLE:
            raise ImportError(
                "supabase is required. Install with: pip install supabase"
            )
        
        supabase_url = os.getenv('SUPABASE_URL')
        supabase_key = os.getenv('SUPABASE_KEY')
        
        if not supabase_url or not supabase_key:
            raise ValueError(
                "SUPABASE_URL and SUPABASE_KEY must be set in environment variables"
            )
        
        self.client: Client = create_client(supabase_url, supabase_key)
    
    def create_user(self, email: Optional[str] = None) -> Dict:
        """
        Create a new user (or anonymous user).
        
        Args:
            email: Optional email address
        
        Returns:
            User data dictionary
        """
        data = {}
        if email:
            data['email'] = email
        
        result = self.client.table('users').insert(data).execute()
        return result.data[0] if result.data else {}
    
    def save_resume(
        self,
        user_id: str,
        resume_text: str,
        filename: str,
        file_type: str
    ) -> Dict:
        """
        Save resume to database.
        
        Args:
            user_id: User UUID
            resume_text: Extracted resume text
            filename: Original filename
            file_type: 'pdf' or 'docx'
        
        Returns:
            Resume data dictionary
        """
        data = {
            'user_id': user_id,
            'resume_text': resume_text,
            'file_name': filename,
            'file_type': file_type
        }
        
        result = self.client.table('resumes').insert(data).execute()
        return result.data[0] if result.data else {}
    
    def save_ats_result(
        self,
        resume_id: str,
        role_selected: Optional[str],
        ats_score: float,
        section_scores: Dict,
        missing_keywords: List[str],
        found_keywords: List[str],
        suggestions: Dict
    ) -> Dict:
        """
        Save ATS analysis result.
        
        Args:
            resume_id: Resume UUID
            role_selected: Role name or None
            ats_score: Overall ATS score
            section_scores: Dictionary of section scores
            missing_keywords: List of missing keywords
            found_keywords: List of found keywords
            suggestions: Suggestions dictionary
        
        Returns:
            Result data dictionary
        """
        data = {
            'resume_id': resume_id,
            'role_selected': role_selected,
            'ats_score': ats_score,
            'section_scores': section_scores,
            'missing_keywords': missing_keywords,
            'found_keywords': found_keywords,
            'suggestions': suggestions
        }
        
        result = self.client.table('ats_results').insert(data).execute()
        return result.data[0] if result.data else {}
    
    def record_download(self, result_id: str, download_type: str = 'pdf') -> Dict:
        """
        Record feedback PDF download.
        
        Args:
            result_id: ATS result UUID
            download_type: Type of download (default: 'pdf')
        
        Returns:
            Download record dictionary
        """
        data = {
            'result_id': result_id,
            'download_type': download_type
        }
        
        result = self.client.table('feedback_downloads').insert(data).execute()
        return result.data[0] if result.data else {}
    
    def get_user_history(self, user_id: str) -> List[Dict]:
        """
        Get user's analysis history.
        
        Args:
            user_id: User UUID
        
        Returns:
            List of analysis results
        """
        result = self.client.table('ats_results')\
            .select('*, resumes(*)')\
            .eq('resumes.user_id', user_id)\
            .order('created_at', desc=True)\
            .execute()
        
        return result.data if result.data else []
    
    def get_result(self, result_id: str) -> Optional[Dict]:
        """
        Get specific ATS result by ID.
        
        Args:
            result_id: Result UUID
        
        Returns:
            Result data dictionary or None
        """
        result = self.client.table('ats_results')\
            .select('*, resumes(*)')\
            .eq('result_id', result_id)\
            .execute()
        
        return result.data[0] if result.data else None
