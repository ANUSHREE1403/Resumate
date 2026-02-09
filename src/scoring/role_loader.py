"""
Role Profile Loader - Manages available role profiles
"""

import json
from pathlib import Path
from typing import List, Dict, Optional


class RoleLoader:
    """Manages loading and listing available role profiles"""
    
    def __init__(self, profiles_dir: Optional[str] = None):
        """
        Initialize role loader.
        
        Args:
            profiles_dir: Directory containing role profile JSON files
        """
        if profiles_dir is None:
            # Default to data/role_profiles relative to this file
            base_path = Path(__file__).parent.parent.parent
            profiles_dir = base_path / 'data' / 'role_profiles'
        
        self.profiles_dir = Path(profiles_dir)
        self._role_cache = None
    
    def get_all_roles(self) -> List[Dict]:
        """
        Get all available role profiles.
        
        Returns:
            List of role dictionaries with name, description, and category
        """
        if self._role_cache is not None:
            return self._role_cache
        
        roles = []
        
        # Role categories
        categories = {
            'IT - Development': [
                'software_engineer',
                'frontend_developer',
                'backend_developer',
                'mobile_developer',
                'data_scientist',
                'machine_learning_engineer',
                'ai_engineer',
                'data_analyst'
            ],
            'IT - Infrastructure': [
                'devops_engineer',
                'cloud_engineer',
                'system_administrator',
                'database_administrator',
                'cybersecurity_analyst'
            ],
            'IT - Quality & Testing': [
                'qa_engineer'
            ],
            'Sales': [
                'sales_representative',
                'sales_manager',
                'business_development'
            ],
            'Product & Management': [
                'product_manager'
            ],
            'Marketing': [
                'marketing_specialist'
            ]
        }
        
        # Load each role profile
        for category, role_files in categories.items():
            for role_file in role_files:
                profile_path = self.profiles_dir / f"{role_file}.json"
                if profile_path.exists():
                    try:
                        with open(profile_path, 'r', encoding='utf-8') as f:
                            role_data = json.load(f)
                            role_data['category'] = category
                            role_data['file_name'] = role_file
                            roles.append(role_data)
                    except Exception as e:
                        # Skip invalid profiles
                        continue
        
        # Add default profile
        default_path = self.profiles_dir / 'default.json'
        if default_path.exists():
            try:
                with open(default_path, 'r', encoding='utf-8') as f:
                    default_data = json.load(f)
                    default_data['category'] = 'General'
                    default_data['file_name'] = 'default'
                    roles.insert(0, default_data)  # Put default first
            except Exception:
                pass
        
        # Sort roles alphabetically by name (but keep General first)
        general_roles = [r for r in roles if r.get('category') == 'General']
        other_roles = [r for r in roles if r.get('category') != 'General']
        other_roles.sort(key=lambda x: x.get('role_name', ''))
        roles = general_roles + other_roles
        
        self._role_cache = roles
        return roles
    
    def get_role_display_names(self) -> List[str]:
        """
        Get list of role display names for UI dropdown.
        
        Returns:
            List of role names sorted alphabetically (General ATS Check first)
        """
        roles = self.get_all_roles()
        role_names = [role['role_name'] for role in roles]
        
        # Separate General ATS Check and sort the rest alphabetically
        general_roles = [name for name in role_names if 'General' in name]
        other_roles = [name for name in role_names if 'General' not in name]
        other_roles.sort()
        
        return general_roles + other_roles
    
    def get_role_by_name(self, role_name: str) -> Optional[Dict]:
        """
        Get role profile by display name.
        
        Args:
            role_name: Display name of the role
        
        Returns:
            Role profile dictionary or None
        """
        roles = self.get_all_roles()
        for role in roles:
            if role['role_name'] == role_name:
                return role
        return None
    
    def get_role_file_path(self, role_name: str) -> Optional[Path]:
        """
        Get file path for a role profile.
        
        Args:
            role_name: Display name of the role
        
        Returns:
            Path to role profile JSON file or None
        """
        role = self.get_role_by_name(role_name)
        if role:
            file_name = role.get('file_name', 'default')
            return self.profiles_dir / f"{file_name}.json"
        return None
    
    def get_roles_by_category(self) -> Dict[str, List[Dict]]:
        """
        Get roles organized by category.
        
        Returns:
            Dictionary mapping category names to lists of roles
        """
        roles = self.get_all_roles()
        categorized = {}
        
        for role in roles:
            category = role.get('category', 'Other')
            if category not in categorized:
                categorized[category] = []
            categorized[category].append(role)
        
        return categorized
