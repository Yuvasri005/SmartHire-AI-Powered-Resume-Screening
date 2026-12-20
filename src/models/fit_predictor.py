import re

# Try to import improved skill extractor, fall back to basic if not available
try:
    from .skill_extractor import calculate_skills_match_improved
    IMPROVED_SKILLS_AVAILABLE = True
except ImportError:
    IMPROVED_SKILLS_AVAILABLE = False

def extract_education_level(resume_text: str) -> str:
    """Detects candidate's highest education level from resume text."""
    text_lower = resume_text.lower()
    
    # PhD check
    if any(term in text_lower for term in ["phd", "ph.d", "doctor of philosophy", "doctorate"]):
        return "PhD"
    
    # Master's check
    if any(term in text_lower for term in ["master", "m.s.", "ms", "mba", "m.b.a.", "m.tech", "m.sc"]):
        return "Master's"
    
    # Bachelor's check
    if any(term in text_lower for term in ["bachelor", "b.s.", "bs", "b.a.", "ba", "b.tech", "b.sc", "undergraduate"]):
        return "Bachelor's"
        
    return "High School / Associate"

def extract_experience_level(resume_text: str) -> str:
    """Detects candidate's estimated experience level based on text heuristics."""
    text_lower = resume_text.lower()
    
    # Executive check
    executive_keywords = ["executive", "director", "vp", "vice president", "chief", "cio", "cto", "cfo", "head of"]
    year_15_keywords = ["15+ years", "16 years", "17 years", "18 years", "20 years", "20+ years"]
    if any(kw in text_lower for kw in executive_keywords) or any(yr in text_lower for yr in year_15_keywords):
        return "Executive"
        
    # Senior check
    senior_keywords = ["senior", "sr.", "lead", "principal", "manager", "architect"]
    year_6_9_keywords = ["6+ years", "7+ years", "8+ years", "9+ years", "6 years", "7 years", "8 years", "9 years", "10 years", "12 years"]
    if any(kw in text_lower for kw in senior_keywords) or any(yr in text_lower for yr in year_6_9_keywords):
        return "Senior"
        
    # Mid check
    year_3_5_keywords = ["3+ years", "4+ years", "5+ years", "3 years", "4 years", "5 years"]
    if any(yr in text_lower for yr in year_3_5_keywords) or "mid-level" in text_lower or "intermediate" in text_lower:
        return "Mid"
        
    return "Entry"

def calculate_education_match(candidate_edu: str, required_edu: str) -> float:
    """Computes a match score for education levels (0.0 to 1.0)."""
    edu_ranking = {
        "High School / Associate": 1,
        "Bachelor's": 2,
        "Master's": 3,
        "PhD": 4
    }
    
    cand_rank = edu_ranking.get(candidate_edu, 1)
    req_rank = edu_ranking.get(required_edu, 2)  # Default to Bachelor's if unknown
    
    if cand_rank >= req_rank:
        return 1.0
    elif req_rank - cand_rank == 1:
        return 0.6
    elif req_rank - cand_rank == 2:
        return 0.3
    else:
        return 0.1

def calculate_experience_match(candidate_exp: str, required_exp: str) -> float:
    """Computes a match score for experience levels (0.0 to 1.0)."""
    exp_ranking = {
        "Entry": 1,
        "Mid": 2,
        "Senior": 3,
        "Executive": 4
    }
    
    cand_rank = exp_ranking.get(candidate_exp, 1)
    # Simplify required exp string to standard categories
    req_exp_str = required_exp.lower()
    
    if "executive" in req_exp_str or "15+" in req_exp_str:
        req_rank = 4
    elif "senior" in req_exp_str or "6-9" in req_exp_str:
        req_rank = 3
    elif "mid" in req_exp_str or "3-5" in req_exp_str:
        req_rank = 2
    else:
        req_rank = 1
        
    if cand_rank >= req_rank:
        return 1.0
    elif req_rank - cand_rank == 1:
        return 0.6
    elif req_rank - cand_rank == 2:
        return 0.3
    else:
        return 0.1

def calculate_skills_match(resume_text: str, required_skills_str: str) -> tuple[float, list[str], list[str]]:
    """
    Computes skills match overlap and extracts matching vs missing skills.
    Uses improved NLP-based extraction if available, otherwise falls back to regex.
    
    Returns:
        tuple: (match_percentage_float, matched_skills_list, missing_skills_list)
    """
    if not required_skills_str:
        return 1.0, [], []
    
    # Try to use improved skill extraction if available
    if IMPROVED_SKILLS_AVAILABLE:
        try:
            return calculate_skills_match_improved(resume_text, required_skills_str, use_spacy=True)
        except Exception:
            # Fall back to basic method if improved extraction fails
            pass
    
    # Original regex-based fallback method
    required_skills = [s.strip() for s in required_skills_str.split("|") if s.strip()]
    if not required_skills:
        return 1.0, [], []
        
    resume_lower = resume_text.lower()
    matched_skills = []
    missing_skills = []
    
    for skill in required_skills:
        # Create a simple word boundary regex to check if skill is in the resume
        # Escaping to avoid regex errors on special chars like C++
        skill_escaped = re.escape(skill.lower())
        pattern = rf"\b{skill_escaped}\b"
        
        if re.search(pattern, resume_lower) or skill.lower() in resume_lower:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)
            
    score = len(matched_skills) / len(required_skills)
    return score, matched_skills, missing_skills

def get_detailed_fit_score(resume_text: str, job_row: dict, semantic_sim: float) -> dict:
    """
    Combines semantic, skills, experience, and education matches into a detailed fit report.
    
    Returns:
        dict: containing final_score, skills_score, experience_score, education_score,
              matched_skills, missing_skills, and qualitative match label.
    """
    # 1. Extracted values
    cand_edu = extract_education_level(resume_text)
    cand_exp = extract_experience_level(resume_text)
    
    # 2. Match calculations
    edu_score = calculate_education_match(cand_edu, job_row.get("education", ""))
    exp_score = calculate_experience_match(cand_exp, job_row.get("experience", ""))
    skills_score, matched_skills, missing_skills = calculate_skills_match(resume_text, job_row.get("skills", ""))
    
    # Ensure semantic similarity isn't negative
    semantic_score = max(0.0, min(1.0, semantic_sim))
    
    # 3. Weighted score calculation
    # Weights: Skills 40%, Semantic 30%, Experience 15%, Education 15%
    final_score = (skills_score * 0.40) + (semantic_score * 0.30) + (exp_score * 0.15) + (edu_score * 0.15)
    final_score_pct = round(final_score * 100, 1)
    
    # Determine label
    if final_score_pct >= 80:
        label = "Excellent Match"
    elif final_score_pct >= 60:
        label = "Good Match"
    elif final_score_pct >= 40:
        label = "Moderate Match"
    else:
        label = "Low Match"
        
    return {
        "final_score": final_score_pct,
        "skills_score": round(skills_score * 100, 1),
        "experience_score": round(exp_score * 100, 1),
        "education_score": round(edu_score * 100, 1),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "candidate_education": cand_edu,
        "candidate_experience": cand_exp,
        "fit_label": label
    }
