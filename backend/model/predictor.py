"""
inni modul untuk memuat model hasil training (best_model.pth)
dan melakukan inferensi terhadap gambar daun singkong yang diunggah
"""

import io
import logging

import torch
import torch.nn as nn
import torch.nn.functional as F
from PIL import Image
from torchvision import transforms

from backend.config import Config

logger = logging.getLogger(__name__)


class ModelNotLoadedError(Exception):
    """dilempar saat prediksi diminta tapi file model belum tersedia."""


class CassavaPredictor:
    """
    Wrapper untuk memuat model sekali saja saat aplikasi start (singleton),
    lalu dipakai berulang kali untuk setiap request prediksi.
    """

    def __init__(self, config: Config):
        self.config = config
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = None
        self.is_loaded = False

        self.transform = transforms.Compose(
            [
                transforms.Resize((config.IMAGE_SIZE, config.IMAGE_SIZE)),
                transforms.ToTensor(),
                transforms.Normalize(mean=config.NORM_MEAN, std=config.NORM_STD),
            ]
        )

        self._try_load_model()

    def _build_architecture(self) -> nn.Module:
        import timm

        model = timm.create_model(self.config.MODEL_ARCH, pretrained=False)
        in_features = model.head.fc.in_features
        model.head.fc = nn.Sequential(
            nn.Dropout(p=0.3),
            nn.Linear(in_features, len(self.config.CLASS_NAMES)),
        )
        return model

    def _try_load_model(self):
        import os

        if not os.path.exists(self.config.MODEL_PATH):
            logger.warning(
                "File model tidak ditemukan di %s. "
                "Letakkan best_model.pth hasil training di folder models/ "
                "agar fitur deteksi dapat berjalan.",
                self.config.MODEL_PATH,
            )
            return

        try:
            model = self._build_architecture()
            state_dict = torch.load(
                self.config.MODEL_PATH, map_location=self.device, weights_only=True
            )
            model.load_state_dict(state_dict)
            model.eval()
            model.to(self.device)

            self.model = model
            self.is_loaded = True
            logger.info("Model %s berhasil dimuat di device %s", self.config.MODEL_ARCH, self.device)
        except Exception:
            logger.exception("Gagal memuat model dari %s", self.config.MODEL_PATH)
            self.model = None
            self.is_loaded = False

    def predict(self, image_bytes: bytes) -> dict:
        """
        Melakukan prediksi terhadap gambar (bytes) dan mengembalikan
        dictionary berisi kelas prediksi, confidence, dan distribusi
        probabilitas seluruh kelas.
        """
        if not self.is_loaded or self.model is None:
            raise ModelNotLoadedError(
                "Model belum tersedia di server. Pastikan file models/best_model.pth sudah diletakkan."
            )

        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        input_tensor = self.transform(image).unsqueeze(0).to(self.device)

        with torch.no_grad():
            output = self.model(input_tensor)
            probabilities = F.softmax(output, dim=1)[0]

        idx_pred = int(probabilities.argmax().item())
        class_names = self.config.CLASS_NAMES

        all_probs = {
            class_names[i]: round(float(probabilities[i].item()) * 100, 2)
            for i in range(len(class_names))
        }

        return {
            "predicted_class": class_names[idx_pred],
            "confidence": round(float(probabilities[idx_pred].item()) * 100, 2),
            "probabilities": all_probs,
        }


# Singleton instance, dipakai oleh backend/app.py
predictor = CassavaPredictor(Config)
