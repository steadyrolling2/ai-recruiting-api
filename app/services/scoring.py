import re
from typing import Dict, List

def extract_keywords(text: str) -> List[str]:
    words = re.findall(r"[A-Za-z][A-Za-z0-9\-\+\.]{2,}", text.lower())
    stopwords = {
        "the", "and", "for", "with", "that", "this", "from", "have", "will",
        "your", "you", "our", "are", "but", "not", "all", "can", "has", "had",
        "into", "their", "role", "job", "years", "year", "team", "work", "using",
    }
    unique = []
    for w in words:
        if w not in stopwords and w not in unique:
            unique.append(w)
    return unique[:80]

def simple_match_score(resume_text: str, job_description: str) -> Dict:
    resume_lower = resume_text.lower()
    keywords = extract_keywords(job_description)

    matched = [kw for kw in keywords if kw in resume_lower]
    missing = [kw for kw in keywords if kw not in resume_lower][:20]

    if not keywords:
        score = 0
    else:
        score = round((len(matched) / len(keywords)) * 100)

    strengths = matched[:15]

    return {
        "score": score,
        "matched_keywords": matched[:25],
        "missing_keywords": missing,
        "strengths": strengths,
        "summary": (
            f"Candidate matched {len(matched)} of {len(keywords)} extracted job keywords."
        ),
    }
