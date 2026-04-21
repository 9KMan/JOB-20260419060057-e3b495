import pytest
from app.services.review_service import ReviewService
from app.models.models import ReviewType, ReviewStatus
from app.core.database import Base, engine
from sqlalchemy.orm import sessionmaker

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    yield session
    session.close()
    Base.metadata.drop_all(bind=engine)


def test_create_review(db_session):
    review = ReviewService.create_review(
        db_session,
        title="Architecture Review",
        review_type=ReviewType.ARCHITECTURE,
        description="Review PostgreSQL schema"
    )
    assert review.id is not None
    assert review.title == "Architecture Review"
    assert review.status == ReviewStatus.PENDING


def test_get_review(db_session):
    review = ReviewService.create_review(
        db_session,
        title="Scaling Analysis",
        review_type=ReviewType.SCALING
    )
    found = ReviewService.get_review(db_session, review.id)
    assert found is not None
    assert found.title == "Scaling Analysis"


def test_update_review_status(db_session):
    review = ReviewService.create_review(
        db_session,
        title="Test Review",
        review_type=ReviewType.CODE_REVIEW
    )
    updated = ReviewService.update_review_status(db_session, review.id, ReviewStatus.COMPLETED)
    assert updated.status == ReviewStatus.COMPLETED
    assert updated.completed_at is not None


def test_add_comment(db_session):
    review = ReviewService.create_review(
        db_session,
        title="Comment Test",
        review_type=ReviewType.SECURITY
    )
    comment = ReviewService.add_comment(
        db_session,
        review_id=review.id,
        author="senior_engineer",
        content="Consider adding input validation",
        file_path="src/handler.py",
        line_number=42
    )
    assert comment.id is not None
    assert comment.author == "senior_engineer"
    assert comment.is_resolved == False