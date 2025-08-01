from PIL import Image
import numpy as np
from model.loader import load_model

def upscale_image(pil_img: Image.Image) -> Image.Image:
    model = load_model()
    img_np = np.array(pil_img)[:, :, ::-1]  # Convert RGB to BGR
    output, _ = model.enhance(img_np)
    return Image.fromarray(output[:, :, ::-1])  # Convert BGR back to RGB
