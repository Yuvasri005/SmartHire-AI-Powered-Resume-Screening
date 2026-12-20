"""
Improved Skill Extraction Module
Uses spaCy for robust NLP-based skill extraction
Maintains backward compatibility with existing fit_predictor module
"""

import re
import spacy
from typing import List, Tuple, Set
from pathlib import Path

# Try to load spaCy model, fall back to basic extraction if not available
try:
    nlp = spacy.load("en_core_web_sm")
    SPACY_AVAILABLE = True
except (ImportError, OSError):
    SPACY_AVAILABLE = False
    print("Warning: spaCy model not available. Using basic skill extraction.")


class SkillExtractor:
    """
    Enhanced skill extraction using spaCy NLP.
    Falls back to regex-based extraction if spaCy is not available.
    """
    
    def __init__(self):
        # Comprehensive skill taxonomies
        self.programming_languages = {
            'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin',
            'go', 'rust', 'typescript', 'scala', 'r', 'matlab', 'perl', 'lua', 'sql',
            'html', 'css', 'bash', 'shell', 'powershell', 'assembly', 'fortran', 'haskell'
        }
        
        self.frameworks = {
            'react', 'angular', 'vue', 'django', 'flask', 'spring', 'express', 'rails',
            'laravel', 'node.js', 'next.js', 'nuxt.js', 'svelte', 'ember', 'backbone',
            'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'pandas', 'numpy',
            'asp.net', 'entity framework', 'hibernate', 'jpa', 'mybatis'
        }
        
        self.databases = {
            'mysql', 'postgresql', 'mongodb', 'redis', 'sqlite', 'oracle', 'sql server',
            'cassandra', 'elasticsearch', 'dynamodb', 'firebase', 'neo4j', 'influxdb',
            'mariadb', 'db2', 'sybase', 'teradata'
        }
        
        self.cloud_platforms = {
            'aws', 'azure', 'google cloud', 'gcp', 'heroku', 'digitalocean', 'linode',
            'alibaba cloud', 'ibm cloud', 'oracle cloud', 'vmware', 'kubernetes',
            'docker', 'terraform', 'ansible', 'chef', 'puppet', 'jenkins', 'gitlab ci'
        }
        
        self.devops_tools = {
            'git', 'github', 'gitlab', 'bitbucket', 'jira', 'confluence', 'slack',
            'ci/cd', 'continuous integration', 'continuous deployment', 'agile', 'scrum',
            'junit', 'selenium', 'cypress', 'jest', 'mocha', 'pytest'
        }
        
        self.soft_skills = {
            'leadership', 'communication', 'teamwork', 'problem solving', 'critical thinking',
            'time management', 'adaptability', 'creativity', 'collaboration', 'interpersonal',
            'presentation', 'negotiation', 'mentoring', 'coaching', 'decision making',
            'analytical thinking', 'strategic planning', 'project management'
        }
        
        self.data_science = {
            'machine learning', 'deep learning', 'natural language processing', 'nlp',
            'computer vision', 'data analysis', 'data visualization', 'statistical analysis',
            'data mining', 'predictive modeling', 'a/b testing', 'experimental design'
        }
        
        # Combine all skills
        self.all_skills = (
            self.programming_languages | self.frameworks | self.databases |
            self.cloud_platforms | self.devops_tools | self.soft_skills |
            self.data_science
        )
    
    def extract_skills_spacy(self, text: str) -> Set[str]:
        """
        Extract skills using spaCy NLP for better accuracy.
        Uses named entity recognition and pattern matching.
        """
        if not SPACY_AVAILABLE:
            return self.extract_skills_regex(text)
        
        doc = nlp(text.lower())
        extracted_skills = set()
        
        # Extract noun phrases and named entities that might be skills
        for chunk in doc.noun_chunks:
            chunk_text = chunk.text.strip()
            if chunk_text in self.all_skills:
                extracted_skills.add(chunk_text)
        
        # Extract individual tokens that match skills
        for token in doc:
            token_text = token.text.strip()
            if token_text in self.all_skills:
                extracted_skills.add(token_text)
        
        # Look for multi-word skills using pattern matching
        for skill in self.all_skills:
            if ' ' in skill:  # Multi-word skill
                if skill in text.lower():
                    extracted_skills.add(skill)
        
        return extracted_skills
    
    def extract_skills_regex(self, text: str) -> Set[str]:
        """
        Fallback regex-based skill extraction.
        Less accurate but doesn't require spaCy.
        """
        text_lower = text.lower()
        extracted_skills = set()
        
        # Check each skill in our taxonomy
        for skill in self.all_skills:
            # Use word boundary matching for single words
            if ' ' not in skill:
                pattern = rf'\b{re.escape(skill)}\b'
                if re.search(pattern, text_lower):
                    extracted_skills.add(skill)
            else:
                # Direct match for multi-word skills
                if skill in text_lower:
                    extracted_skills.add(skill)
        
        return extracted_skills
    
    def extract_skills(self, text: str, use_spacy: bool = True) -> Set[str]:
        """
        Main skill extraction method.
        Automatically chooses best method available.
        
        Args:
            text: Resume text to extract skills from
            use_spacy: Whether to use spaCy if available
            
        Returns:
            Set of extracted skills
        """
        if use_spacy and SPACY_AVAILABLE:
            return self.extract_skills_spacy(text)
        else:
            return self.extract_skills_regex(text)
    
    def categorize_skills(self, skills: Set[str]) -> dict:
        """
        Categorize extracted skills into categories.
        
        Args:
            skills: Set of extracted skills
            
        Returns:
            Dictionary with skill categories
        """
        categorized = {
            'programming_languages': set(),
            'frameworks': set(),
            'databases': set(),
            'cloud_platforms': set(),
            'devops_tools': set(),
            'soft_skills': set(),
            'data_science': set()
        }
        
        for skill in skills:
            if skill in self.programming_languages:
                categorized['programming_languages'].add(skill)
            elif skill in self.frameworks:
                categorized['frameworks'].add(skill)
            elif skill in self.databases:
                categorized['databases'].add(skill)
            elif skill in self.cloud_platforms:
                categorized['cloud_platforms'].add(skill)
            elif skill in self.devops_tools:
                categorized['devops_tools'].add(skill)
            elif skill in self.soft_skills:
                categorized['soft_skills'].add(skill)
            elif skill in self.data_science:
                categorized['data_science'].add(skill)
        
        return categorized


# Global instance for reuse
_skill_extractor = None

def get_skill_extractor() -> SkillExtractor:
    """Get or create skill extractor instance."""
    global _skill_extractor
    if _skill_extractor is None:
        _skill_extractor = SkillExtractor()
    return _skill_extractor


def extract_skills_from_resume(resume_text: str, use_spacy: bool = True) -> Set[str]:
    """
    Convenience function to extract skills from resume text.
    Maintains backward compatibility with existing code.
    
    Args:
        resume_text: Resume text to analyze
        use_spacy: Whether to use spaCy if available
        
    Returns:
        Set of extracted skills
    """
    extractor = get_skill_extractor()
    return extractor.extract_skills(resume_text, use_spacy)


def calculate_skills_match_improved(
    resume_text: str, 
    required_skills_str: str,
    use_spacy: bool = True
) -> Tuple[float, List[str], List[str]]:
    """
    Improved skills matching using NLP-based extraction.
    Maintains same API as original calculate_skills_match for compatibility.
    
    Args:
        resume_text: Resume text
        required_skills_str: Required skills string (pipe-separated)
        use_spacy: Whether to use spaCy for extraction
        
    Returns:
        Tuple of (match_percentage, matched_skills, missing_skills)
    """
    if not required_skills_str:
        return 1.0, [], []
    
    # Split required skills
    required_skills = [s.strip().lower() for s in required_skills_str.split("|") if s.strip()]
    if not required_skills:
        return 1.0, [], []
    
    # Extract skills from resume using improved method
    extractor = get_skill_extractor()
    resume_skills = extractor.extract_skills(resume_text, use_spacy)
    
    # Normalize required skills for comparison
    required_skills_normalized = [skill.lower().replace(' ', '_') for skill in required_skills]
    resume_skills_normalized = [skill.lower().replace(' ', '_') for skill in resume_skills]
    
    # Find matched and missing skills
    matched_skills = []
    missing_skills = []
    
    for req_skill in required_skills:
        req_normalized = req_skill.lower().replace(' ', '_')
        
        # Check for exact match or close match
        if req_normalized in resume_skills_normalized:
            matched_skills.append(req_skill)
        elif req_skill.lower() in resume_skills:
            matched_skills.append(req_skill)
        else:
            missing_skills.append(req_skill)
    
    # Calculate match percentage
    if required_skills:
        match_percentage = len(matched_skills) / len(required_skills)
    else:
        match_percentage = 1.0
    
    return match_percentage, matched_skills, missing_skills
