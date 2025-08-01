import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PIL import Image
import requests
from model.inference import upscale_image

def test_upscale():
    img = Image.open(requests.get(
        "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7c/Magyar_Timea.jpg/800px-Magyar_Timea.jpg",
        stream=True).raw).convert("RGB")

    upscaled = upscale_image(img)
    assert isinstance(upscaled, Image.Image), "Output is not a valid image"
    upscaled.save("test_upscaled.jpg")
    print("✅ Test passed: Image upscaled and saved.")

if __name__ == "__main__":
    test_upscale()
