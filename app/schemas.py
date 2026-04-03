from pydantic import BaseModel, Field
from typing import List

class ResumeParseRequest(BaseModel):
    resume_text: str = Field(..., min_length=20)

class ResumeScoreRequest(BaseModel):
    resume_text: str = Field(..., min_length=20)
    job_description: str = Field(..., min_length=20)

class OutreachRequest(BaseModel):
    candidate_name: str
    recruiter_name: str
    company_name: str
    role_title: str
    candidate_background: str
    tone: str = "professional"

class EmailRewriteRequest(BaseModel):
    email_text: str = Field(..., min_length=10)
    goal: str = "Make this email clearer and more professional."
    tone: str = "professional"

class CandidateProfile(BaseModel):
    candidate_name: str
    resume_text: str

class CandidateMatchRequest(BaseModel):
    job_description: str = Field(..., min_length=20)
    candidates: List[CandidateProfile]
