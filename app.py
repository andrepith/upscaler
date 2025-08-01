# app.py
from fastapi import FastAPI
from api.routes import router as api_router

app = FastAPI(
    title="Image Upscaler API",
    description="Upscale images using RealESRGAN",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api")
 