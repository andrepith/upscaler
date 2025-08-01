from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image
from io import BytesIO
from model.inference import upscale_image

router = APIRouter()

@router.post("/upscale")
async def upscale_image_api(file: UploadFile = File(...)):
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Only JPEG or PNG images are supported.")

    try:
        contents = await file.read()
        image = Image.open(BytesIO(contents)).convert("RGB")
        upscaled = upscale_image(image)

        # Convert to in-memory JPEG for response
        buffer = BytesIO()
        upscaled.save(buffer, format="JPEG")
        buffer.seek(0)

        return {
            "message": "Image upscaled successfully",
            "size": upscaled.size
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
