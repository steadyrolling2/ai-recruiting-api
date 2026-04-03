from typing import List, Dict
from app.services.openai_service import OpenAIService
from app.services.scoring import simple_match_score

class RecruitingService:
    def __init__(self):
        self.ai = OpenAIService()

    def parse_resume(self, resume_text: str) -> Dict:
        if self.ai.enabled:
            system_prompt = (
                "You extract structured recruiting data from resumes. "
                "Return strict JSON only."
            )
            user_prompt = f'''
            Extract the following fields from this resume:
            - full_name
            - email
            - phone
            - location
            - summary
            - skills (array)
            - employers (array of objects with company, title, dates)
            - education (array of objects with school, degree, dates)
            - certifications (array)

            Resume:
            """{resume_text}"""
            '''
            return self.ai.json_completion(system_prompt, user_prompt)

        return {
            "full_name": "",
            "email": "",
            "phone": "",
            "location": "",
            "summary": resume_text[:300],
            "skills": [],
            "employers": [],
            "education": [],
            "certifications": [],
            "note": "OpenAI key not configured, returned fallback response.",
        }

    def score_resume(self, resume_text: str, job_description: str) -> Dict:
        base_score = simple_match_score(resume_text, job_description)

        if self.ai.enabled:
            system_prompt = (
                "You are a senior recruiting evaluator. "
                "Return strict JSON only."
            )
            user_prompt = f'''
            Evaluate how well this resume matches the job description.

            Return JSON with:
            - score (0-100)
            - strengths (array)
            - gaps (array)
            - recommendation (string)
            - interview_questions (array of 5 strings)

            Resume:
            """{resume_text}"""

            Job Description:
            """{job_description}"""
            '''
            ai_result = self.ai.json_completion(system_prompt, user_prompt)
            ai_result["rule_based_score"] = base_score["score"]
            ai_result["matched_keywords"] = base_score["matched_keywords"]
            ai_result["missing_keywords"] = base_score["missing_keywords"]
            return ai_result

        return {
            **base_score,
            "gaps": base_score["missing_keywords"][:10],
            "recommendation": "Manual review recommended.",
            "interview_questions": [
                "Can you walk me through your most relevant experience for this role?",
                "Which tools or systems have you used that align with this position?",
                "Tell me about a measurable result you delivered in a similar role.",
                "What parts of this job are strongest in your background?",
                "Where would you need the most ramp-up time?",
            ],
            "note": "OpenAI key not configured, returned rule-based score only.",
        }

    def generate_outreach(
        self,
        candidate_name: str,
        recruiter_name: str,
        company_name: str,
        role_title: str,
        candidate_background: str,
        tone: str = "professional",
    ) -> Dict:
        if self.ai.enabled:
            system_prompt = "You write high-converting recruiter outreach."
            user_prompt = f'''
            Write a concise recruiting outreach email.

            Candidate name: {candidate_name}
            Recruiter name: {recruiter_name}
            Company: {company_name}
            Role title: {role_title}
            Candidate background: {candidate_background}
            Tone: {tone}

            Return only the final email body.
            '''
            email_body = self.ai.text_completion(system_prompt, user_prompt)
        else:
            email_body = (
                f"Hi {candidate_name},\n\n"
                f"I came across your background and thought you could be a strong fit "
                f"for a {role_title} opportunity with {company_name}. "
                f"Your experience in {candidate_background} stood out. "
                f"I'd love to connect and share a few details if you're open to it.\n\n"
                f"Best,\n{recruiter_name}"
            )

        return {
            "subject_line": f"Potential fit: {role_title} at {company_name}",
            "email_body": email_body,
        }

    def rewrite_email(self, email_text: str, goal: str, tone: str = "professional") -> Dict:
        if self.ai.enabled:
            system_prompt = (
                "You rewrite emails so they are clearer, better structured, and aligned "
                "to the requested tone. Return only the final rewritten email."
            )
            user_prompt = f'''
            Rewrite this email.

            Goal: {goal}
            Tone: {tone}

            Original email:
            """{email_text}"""
            '''
            rewritten = self.ai.text_completion(system_prompt, user_prompt)
        else:
            rewritten = email_text

        return {
            "original_email": email_text,
            "rewritten_email": rewritten,
            "goal": goal,
            "tone": tone,
            "note": None if self.ai.enabled else "OpenAI key not configured, returned original email.",
        }

    def match_candidates(self, candidates: List[Dict], job_description: str) -> Dict:
        ranked = []
        for candidate in candidates:
            result = simple_match_score(candidate["resume_text"], job_description)
            ranked.append({
                "candidate_name": candidate["candidate_name"],
                "score": result["score"],
                "matched_keywords": result["matched_keywords"][:10],
                "summary": result["summary"],
            })

        ranked.sort(key=lambda x: x["score"], reverse=True)
        return {"ranked_candidates": ranked}
