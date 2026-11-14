import logging
import os

from flask import Flask, jsonify, render_template, request

from backend.config import Config
from backend.utils.disease_info import DISEASE_INFO

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def allowed_file(filename: str) -> bool:
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS
    )


def create_app() -> Flask:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "templates"),
        static_folder=os.path.join(base_dir, "static"),
    )
    app.config.from_object(Config)


    # HAlaman
    @app.route("/")
    def beranda():
        return render_template("index.html", active_page="beranda")

    @app.route("/demo")
    def demo():
        return render_template("demo.html", active_page="demo")

    @app.route("/informasi")
    def informasi():
        return render_template(
            "informasi.html", active_page="informasi", diseases=DISEASE_INFO
        )

    @app.route("/tentang")
    def tentang():
        return render_template("tentang.html", active_page="tentang")

   
   
    # API
    @app.route("/api/predict", methods=["POST"])
    def predict():
    
        from backend.model.predictor import ModelNotLoadedError, predictor

        if "image" not in request.files:
            return jsonify({"success": False, "error": "Tidak ada gambar yang dikirim."}), 400

        file = request.files["image"]

        if file.filename == "":
            return jsonify({"success": False, "error": "Nama file kosong."}), 400

        if not allowed_file(file.filename):
            return (
                jsonify(
                    {
                        "success": False,
                        "error": "Format file tidak didukung. Gunakan PNG, JPG, atau JPEG.",
                    }
                ),
                400,
            )

        try:
            image_bytes = file.read()
            result = predictor.predict(image_bytes)
        except ModelNotLoadedError as exc:
            logger.warning("Prediksi gagal: %s", exc)
            return jsonify({"success": False, "error": str(exc)}), 503
        except Exception as exc:
            logger.exception("Terjadi kesalahan saat memproses gambar")
            error_message = "Gagal memproses gambar. Pastikan file yang diunggah valid."
            payload = {"success": False, "error": error_message}
            if app.config.get("DEBUG"):
                # Hanya ditampilkan saat FLASK_DEBUG=1, membantu debugging lokal.
                payload["debug_detail"] = f"{type(exc).__name__}: {exc}"
            return jsonify(payload), 500

        predicted_class = result["predicted_class"]
        info = DISEASE_INFO.get(predicted_class, {})

        return jsonify(
            {
                "success": True,
                "predicted_class": predicted_class,
                "display_name": info.get("display_name", predicted_class),
                "status_level": info.get("status_level", "perhatian"),
                "category": info.get("category", "-"),
                "confidence": result["confidence"],
                "probabilities": result["probabilities"],
                "description": info.get("description", ""),
                "symptoms": info.get("symptoms", []),
                "treatment": info.get("treatment", []),
                "prevention": info.get("prevention", []),
            }
        )

    @app.route("/api/health")
    def health():
        from backend.model.predictor import predictor

        return jsonify({"status": "ok", "model_loaded": predictor.is_loaded})

    @app.errorhandler(413)
    def too_large(_e):
        return (
            jsonify({"success": False, "error": "Ukuran file terlalu besar (maks. 8MB)."}),
            413,
        )

    return app


app = create_app()
