
````markdown
---
title: Image Upscaler API
emoji: 🔼
colorFrom: blue
colorTo: indigo
sdk: docker
pinned: false
---

# 🔼 Image Upscaler API (RealESRGAN_x4plus)

This Space provides an **image upscaling API** using `RealESRGAN_x4plus`, designed to enhance low-resolution images with high-quality details — no GPU required. Perfect for restoring or improving photo quality.

### ✅ Features

- Model: [RealESRGAN_x4plus](https://github.com/xinntao/Real-ESRGAN)
- CPU-only (free tier compatible)
- REST API via FastAPI
- Accepts `.jpg`, `.png` images
- Returns upscaled JPEG image

---

## 🚀 API Usage

### 🔁 POST `/api/upscale`

**Request:**
```bash
curl -X POST https://<your-space-id>.hf.space/api/upscale \
  -F "file=@your_image.jpg" \
  --output upscaled.jpg
````

**Response:**

* Returns `image/jpeg` content
* You can save it directly via `--output`

---

## 🛠️ Folder Structure

```
image_upscaler_api/
├── app.py
├── model/
│   ├── loader.py
│   └── inference.py
├── api/
│   └── routes.py
├── utils/
│   └── image_io.py
├── config/
│   └── settings.py
├── requirements.txt
├── README.md
└── .gitattributes
```

---

## 🧠 Model Credits

* [Real-ESRGAN GitHub](https://github.com/xinntao/Real-ESRGAN)
* Modified for FastAPI and Hugging Face CPU deployment

---

## 🧪 Test Locally

```bash
uvicorn app:app --reload
```

Then test via:

```bash
curl -X POST http://localhost:8000/api/upscale \
  -F "file=@data/sample.jpg" \
  --output output.jpg
```

---

## 🧩 Coming Soon (Optional Ideas)

* Upload + preview UI
* Real-time enhancement
* Batch image support

```

---

Let me know once you've saved this and are ready for the **final Hugging Face Space config** step (`Dockerfile` + `.gitattributes` check + push instructions).
```
