from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.core.database import get_db
from app.services.ai_service import ai_service

router = APIRouter(prefix="/api/ai", tags=["ai"])


class CodeAnalysisRequest(BaseModel):
    code: str
    context: str = ""


class ArchitectureReviewRequest(BaseModel):
    schema: str
    requirements: str


class ScalingAssessmentRequest(BaseModel):
    metrics: dict


@router.post("/analyze-code")
def analyze_code(request: CodeAnalysisRequest):
    result = ai_service.analyze_code(request.code, request.context)
    return {"analysis": result}


@router.post("/review-architecture")
def review_architecture(request: ArchitectureReviewRequest):
    result = ai_service.review_architecture(request.schema, request.requirements)
    return {"review": result}


@router.post("/assess-scaling")
def assess_scaling(request: ScalingAssessmentRequest):
    result = ai_service.assess_scaling_needs(request.metrics)
    return {"assessment": result}