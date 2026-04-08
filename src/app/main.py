from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from src.app.routes import router
from src.utils.logger import logger
import uvicorn
import os

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Diabetes Risk Prediction API...")
    yield
    logger.info("Shutting down Diabetes Risk Prediction API...")

app = FastAPI(
    title="Real-Time Diabetes Risk Prediction API",
    description="Azure-integrated ML Pipeline for Diabetes Risk Assessment",
    version="1.0.0",
    lifespan=lifespan
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routes
app.include_router(router)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("src.app.main:app", host="0.0.0.0", port=port, reload=True)
