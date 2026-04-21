from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import reviews, ai
from app.core.database import Base, engine
from app.core.config import settings
from app.core.logging import logger

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="Technical Oversight API for Multi-Agent AI Systems",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(reviews.router)
app.include_router(ai.router)


@app.get("/")
def root():
    return {
        "service": settings.APP_NAME,
        "status": "operational",
        "environment": settings.ENVIRONMENT
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.on_event("startup")
async def startup_event():
    logger.info(f"Starting {settings.APP_NAME} in {settings.ENVIRONMENT} mode")


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down service")