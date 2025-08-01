---
title: Image Upscaler API
emoji: 🔍
colorFrom: indigo
colorTo: purple
sdk: docker
pinned: false
app_file: app.py
---

# 🔍 Image Upscaler API

A FastAPI service to upscale low-resolution images using [RealESRGAN_x4plus](https://github.com/xinntao/Real-ESRGAN). Deployed on Hugging Face Spaces (CPU-only).

## 🚀 Usage

1. Send a POST request to `/upscale` endpoint:
   - `image`: image file (form-data)
   - or `image_url`: public image URL (string)

2. Returns the upscaled image as `image/jpeg`.

## 🧠 Model

- RealESRGAN_x4plus (pretrained model for general image super-resolution)
- Processed via `basicsr` + `realesrgan` pipelines

## 🐳 Deployment

Uses Docker SDK (FastAPI + Uvicorn + model + dependencies) on Hugging Face Spaces.

