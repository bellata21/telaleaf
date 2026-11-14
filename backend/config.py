
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Config:
    MODEL_DIR = os.path.join(BASE_DIR, "models")
    MODEL_PATH = os.path.join(MODEL_DIR, "best_model.pth")
    MODEL_ARCH = "mobilevitv2_100"

    # Urutan kelas HARUS sama persis dengan urutan folder dataset saat training
    CLASS_NAMES = [
        "bacterial blight",
        "brown spot",
        "green mite",
        "healthy",
        "mosaic",
    ]

    # normalisasi ImageNet 
    IMAGE_SIZE = 224
    NORM_MEAN = [0.485, 0.456, 0.406]
    NORM_STD = [0.229, 0.224, 0.225]

    # upload constraints
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024  # 8 MB

    # Flask
    SECRET_KEY = os.environ.get("SECRET_KEY", "ganti-dengan-secret-key-produksi")
    DEBUG = os.environ.get("FLASK_DEBUG", "0") == "1"
