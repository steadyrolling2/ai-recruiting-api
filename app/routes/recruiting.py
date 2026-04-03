from fastapi import APIRouter, HTTPException
from app.schemas import (
    ResumeParseRequest,
    ResumeScoreRequest,
    OutreachRequest,
    EmailRewriteRequest,
    CandidateMatchRequest,
)
from app.services.recruiting_service import RecruitingService

router = APIRouter()
service = RecruitingService()

@router.post("/parse-resume")
def parse_resume(payload: ResumeParseRequest):
    try:
        return service.parse_resume(payload.resume_text)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.post("/score-resume")
def score_resume(payload: ResumeScoreRequest):
    try:
        return service.score_resume(
            resume_text=payload.resume_text,
            job_description=payload.job_description
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.post("/generate-outreach")
def generate_outreach(payload: OutreachRequest):
    try:
        return service.generate_outreach(
            candidate_name=payload.candidate_name,
            recruiter_name=payload.recruiter_name,
            company_name=payload.company_name,
            role_title=payload.role_title,
            candidate_background=payload.candidate_background,
            tone=payload.tone,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.post("/rewrite-email")
def rewrite_email(payload: EmailRewriteRequest):
    try:
        return service.rewrite_email(
            email_text=payload.email_text,
            goal=payload.goal,
            tone=payload.tone,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@router.post("/match-candidates")
def match_candidates(payload: CandidateMatchRequest):
    try:
        return service.match_candidates(
            candidates=payload.candidates,
            job_description=payload.job_description,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
