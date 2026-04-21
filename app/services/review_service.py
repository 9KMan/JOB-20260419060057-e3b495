from sqlalchemy.orm import Session
from app.models.models import Review, ReviewStatus, ReviewType, Comment
from app.core.logging import logger
from datetime import datetime


class ReviewService:
    @staticmethod
    def create_review(db: Session, title: str, review_type: ReviewType, description: str = None, repository_url: str = None) -> Review:
        review = Review(
            title=title,
            description=description,
            review_type=review_type,
            repository_url=repository_url,
            status=ReviewStatus.PENDING
        )
        db.add(review)
        db.commit()
        db.refresh(review)
        logger.info(f"Created review {review.id}: {title}")
        return review

    @staticmethod
    def get_review(db: Session, review_id: int) -> Review:
        return db.query(Review).filter(Review.id == review_id, Review.is_active == True).first()

    @staticmethod
    def list_reviews(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Review).filter(Review.is_active == True).offset(skip).limit(limit).all()

    @staticmethod
    def update_review_status(db: Session, review_id: int, status: ReviewStatus) -> Review:
        review = ReviewService.get_review(db, review_id)
        if review:
            review.status = status
            if status == ReviewStatus.COMPLETED:
                review.completed_at = datetime.utcnow()
            db.commit()
            db.refresh(review)
            logger.info(f"Updated review {review_id} status to {status}")
        return review

    @staticmethod
    def add_comment(db: Session, review_id: int, author: str, content: str, line_number: int = None, file_path: str = None) -> Comment:
        comment = Comment(
            review_id=review_id,
            author=author,
            content=content,
            line_number=line_number,
            file_path=file_path
        )
        db.add(comment)
        db.commit()
        db.refresh(comment)
        logger.info(f"Added comment {comment.id} to review {review_id}")
        return comment


review_service = ReviewService()