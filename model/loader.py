import os
from realesrgan import RealESRGANer
from basicsr.archs.rrdbnet_arch import RRDBNet  # ✅ Use basicsr version instead

_model = None

def load_model():
    global _model
    if _model is None:
        model_path = "model/weights/RealESRGAN_x4plus.pth"

        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found at {model_path}")

        model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64,
                        num_block=23, num_grow_ch=32, scale=4)

        _model = RealESRGANer(
            scale=4,
            model_path=model_path,
            model=model,
            tile=0,
            tile_pad=10,
            pre_pad=0,
            half=False
        )
    return _model
