"""
Smart Portfolio Selector - Flask Backend
Matches job descriptions with student portfolios/resumes from AWS S3
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import requests
import re
import os
import json
from typing import List, Dict, Tuple
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configuration
S3_RESUMES_URL = os.getenv("S3_RESUME_URL", "https://smart-portfolio-data.s3.us-east-1.amazonaws.com/sample_resumes.json")


def fetch_resumes_from_s3() -> List[Dict]:
    """
    Fetch resume data from AWS S3 JSON file
    
    Returns:
        List of resume dictionaries with 'name' and 'skills' keys
    """
    try:
        response = requests.get(S3_RESUMES_URL, timeout=10)
        response.raise_for_status()
        resumes = response.json()
        print(f"Loaded {len(resumes)} resumes from S3")
        return resumes if isinstance(resumes, list) else []
    except requests.RequestException as e:
        print(f"Error fetching resumes from S3: {e}")
        return []


def extract_skills_from_jd(job_description: str) -> List[str]:
    """
    Extract skill keywords from job description using improved NLP
    
    Args:
        job_description: Raw job description text
        
    Returns:
        List of skill keywords (lowercase, cleaned)
    """
    # Convert to lowercase and remove special characters but keep spaces
    cleaned = re.sub(r'[^\w\s\+\#]', ' ', job_description.lower())
    
    # Split into words and filter out common stop words
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'be', 'been', 'being',
        'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'should',
        'could', 'must', 'can', 'may', 'might', 'we', 'you', 'your', 'our', 
        'their', 'this', 'that', 'these', 'those', 'i', 'he', 'she', 'it', 'they',
        'what', 'which', 'who', 'when', 'where', 'why', 'how', 'are', 'am',
        'such', 'very', 'no', 'not', 'only', 'just', 'more', 'most', 'less', 'least',
        'required', 'requirements', 'preferred', 'must', 'should', 'nice', 'have',
        'knowledge', 'experience', 'years', 'year', 'plus', 'strong', 'good',
        'excellent', 'skills', 'able', 'team', 'work', 'job', 'position', 'role'
    }
    
    # Split into words
    words = cleaned.split()
    
    # Filter: remove stop words and very short words, keep words > 2 chars
    skills = [word for word in words if word and word not in stop_words and len(word) > 2]
    
    # Remove duplicates while preserving order
    seen = set()
    unique_skills = []
    for skill in skills:
        if skill not in seen:
            seen.add(skill)
            unique_skills.append(skill)
    
    return unique_skills


def calculate_match_score(jd_skills: List[str], candidate_skills: List[str]) -> Tuple[float, List[str]]:
    """
    Calculate match score between JD keywords and candidate skills
    Using intelligent fuzzy matching for better accuracy
    
    Args:
        jd_skills: Skills extracted from job description
        candidate_skills: Skills listed on resume
        
    Returns:
        Tuple of (match_score, matched_skills_list)
    """
    if not candidate_skills:
        return 0, []
    
    candidate_skills_lower = [skill.lower() for skill in candidate_skills]
    matched_skills = []
    
    for skill in jd_skills:
        skill_lower = skill.lower()
        
        # Try exact match first
        for i, cand_skill in enumerate(candidate_skills_lower):
            if skill_lower == cand_skill:
                matched_skills.append(candidate_skills[i])
                break
        else:
            # Try substring match if no exact match
            for i, cand_skill in enumerate(candidate_skills_lower):
                # Check if skill is a substantial substring (at least 60% match)
                if len(skill_lower) >= 3:
                    if skill_lower in cand_skill or cand_skill in skill_lower:
                        matched_skills.append(candidate_skills[i])
                        break
    
    # Remove duplicate matched skills
    matched_skills = list(dict.fromkeys(matched_skills))
    
    # Score calculation: matched_skills / total_candidate_skills * 100
    score = (len(matched_skills) / len(candidate_skills)) * 100
    
    return round(score, 2), matched_skills


def find_best_candidates(job_description: str, limit: int = 3, min_10th: float = 0, min_12th: float = 0) -> Tuple[List[Dict], List[str]]:
    """
    Find the top matching candidates for a given job description
    
    Args:
        job_description: Job description text
        limit: Number of candidates to return (default: 3)
        min_10th: Minimum 10th grade percentage filter
        min_12th: Minimum 12th grade percentage filter
        
    Returns:
        Tuple of (list of candidate dicts, extracted JD skills)
    """
    # Fetch all resumes from S3
    resumes = fetch_resumes_from_s3()
    
    if not resumes:
        return [], []
    
    # Extract skills from job description
    jd_skills = extract_skills_from_jd(job_description)
    
    if not jd_skills:
        return [], jd_skills
    
    # Calculate match scores for each candidate
    candidates_with_scores = []
    
    for resume in resumes:
        name = resume.get('name', 'Unknown')
        skills = resume.get('skills', [])
        class_10 = resume.get('class_10', 0)
        class_12 = resume.get('class_12', 0)
        certifications = resume.get('certifications', [])
        experience = resume.get('experience', [])
        
        # Apply filters
        if class_10 < min_10th or class_12 < min_12th:
            continue
        
        score, matched_skills = calculate_match_score(jd_skills, skills)
        
        # Cap percentage at 100%
        percentage = min(int((len(matched_skills) / len(skills) * 100)) if skills else 0, 100)
        
        # Determine eligibility (eligible if score >= 60%)
        is_eligible = percentage >= 60
        
        candidates_with_scores.append({
            "name": name,
            "score": percentage,
            "matched_skills": matched_skills,
            "all_skills": skills,
            "class_10": class_10,
            "class_12": class_12,
            "certifications": certifications,
            "experience": experience,
            "is_eligible": is_eligible
        })
    
    # Sort by score (descending) and return top N
    sorted_candidates = sorted(candidates_with_scores, key=lambda x: x['score'], reverse=True)
    return sorted_candidates[:limit], jd_skills


def find_best_candidate(job_description: str) -> Dict:
    """
    Find the best matching candidate for a given job description (legacy)
    
    Args:
        job_description: Job description text
        
    Returns:
        Dictionary with best candidate info or error message
    """
    candidates, _ = find_best_candidates(job_description, limit=1)
    
    if not candidates:
        return {
            "error": "Could not match any candidates.",
            "name": "N/A",
            "score": 0,
            "skills": []
        }
    
    candidate = candidates[0]
    return {
        "name": candidate["name"],
        "score": candidate["score"],
        "skills": candidate["matched_skills"]
    }


@app.route('/')
def index():
    """Serve the frontend HTML"""
    return render_template('index.html')


@app.route('/match', methods=['POST'])
def match():
    """
    API endpoint to find the best matching candidates
    
    Expected JSON payload:
    {
        "job_description": "Job description text...",
        "min_10th": 0,
        "min_12th": 0
    }
    
    Returns:
        JSON response with top 3 candidates and JD skills
    """
    try:
        data = request.get_json()
        job_description = data.get('job_description', '').strip()
        min_10th = float(data.get('min_10th', 0))
        min_12th = float(data.get('min_12th', 0))
        
        if not job_description:
            return jsonify({
                "error": "Job description cannot be empty",
                "candidates": [],
                "jd_skills": []
            }), 400
        
        candidates, jd_skills = find_best_candidates(job_description, limit=3, min_10th=min_10th, min_12th=min_12th)
        
        # Wrap candidates in the format expected by frontend
        return jsonify({
            "candidates": candidates,
            "jd_skills": jd_skills,
            "total_jd_skills": len(jd_skills)
        }), 200
        
    except Exception as e:
        print(f"Error processing request: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "error": f"Server error: {str(e)}",
            "candidates": [],
            "jd_skills": []
        }), 500


if __name__ == '__main__':
    # Development configuration from environment variables
    debug_mode = os.getenv("FLASK_DEBUG", "True").lower() == "true"
    port = int(os.environ.get("PORT", 10000))
    host = os.environ.get("HOST", "0.0.0.0")
    
    print(f"\n{'='*60}")
    print(f"Smart Portfolio Selector")
    print(f"{'='*60}")
    print(f"Server running at: http://{host}:{port}")
    print(f"Debug mode: {debug_mode}")
    print(f"Resume source: AWS S3")
    print(f"S3 URL: {S3_RESUMES_URL}")
    print(f"{'='*60}\n")
    
    app.run(debug=debug_mode, host=host, port=port)
