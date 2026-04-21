from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from app.core.database import get_db
from app.services.review_service import review_service
from app.models.models import ReviewType, ReviewStatus

router = APIRouter(prefix="/api/reviews", tags=["reviews"])


class ReviewCreate(BaseModel):
    title: str
    review_type: ReviewType
    description: str = None
    repository_url: str = None


class ReviewResponse(BaseModel):
    id: int
    title: str
    review_type: ReviewType
    status: ReviewStatus
    description: str = None
    repository_url: str = None
    created_at: str
    updated_at: str = None

    class Config:
        from_attributes = True


class CommentCreate(BaseModel):
    author: str
    content: str
    line_number: int = None
    file_path: str = None


@router.post("/", response_model=ReviewResponse, status_code=status.HTTP_201_CREATED)
def create_review(review: ReviewCreate, db: Session = Depends(get_db)):
    return review_service.create_review(
        db,
        title=review.title,
        review_type=review.review_type,
        description=review.description,
        repository_url=review.repository_url
    )


@router.get("/", response_model=List[ReviewResponse])
def list_reviews(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    reviews = review_service.list_reviews(db, skip=skip, limit=limit)
    return reviews


@router.get("/{review_id}", response_model=ReviewResponse)
def get_review(review_id: int, db: Session = Depends(get_db)):
    review = review_service.get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.patch("/{review_id}/status")
def update_review_status(review_id: int, status: ReviewStatus, db: Session = Depends(get_db)):
    review = review_service.update_review_status(db, review_id, status)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.post("/{review_id}/comments")
def add_comment(review_id: int, comment: CommentCreate, db: Session = Depends(get_db)):
    review = review_service.get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review_service.add_comment(
        db,
        review_id=review_id,
        author=comment.author,
        content=comment.content,
        line_number=comment.line_number,
        file_path=comment.file_path
    )