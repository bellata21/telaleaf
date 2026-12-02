/**
 * demo.js — Mengelola proses unggah gambar, pengambilan foto melalui kamera,
 * pengiriman gambar untuk prediksi, serta menampilkan hasil analisis penyakit
 */

document.addEventListener("DOMContentLoaded", () => {
  const dropzone = document.getElementById("dropzone");
  const dropzoneContent = document.getElementById("dropzone-content");
  const fileInput = document.getElementById("file-input");
  const previewImage = document.getElementById("preview-image");

  const btnUpload = document.getElementById("btn-upload");
  const btnCamera = document.getElementById("btn-camera");
  const btnAnalyze = document.getElementById("btn-analyze");
  const btnReset = document.getElementById("btn-reset");

  const resultEmpty = document.getElementById("result-empty");
  const resultLoading = document.getElementById("result-loading");
  const resultError = document.getElementById("result-error");
  const resultErrorText = document.getElementById("result-error-text");
  const resultContent = document.getElementById("result-content");

  const MAX_FILE_SIZE = 4.3 * 1024 * 1024; 
  const ALLOWED_TYPES = /^image\/(png|jpeg|jpg)$/i;
  let selectedFile = null;

  // Helpers
  function showResultState(state) {
    resultEmpty.hidden = state !== "empty";
    resultLoading.hidden = state !== "loading";
    resultError.hidden = state !== "error";
    resultContent.hidden = state !== "content";
  }

  function setPreview(file) {
    // 1. validasi format berkas
    if (!file.type || !ALLOWED_TYPES.test(file.type)) {
      fileInput.value = "";
      resultErrorText.textContent =
        "Format berkas tidak didukung. Gunakan gambar berformat PNG, JPG, atau JPEG.";
      showResultState("error");
      return;
    }

    // 2. Validasi ukuran berkas maksimal 
    if (file.size > MAX_FILE_SIZE) {
      fileInput.value = "";
      resultErrorText.textContent =
        "Ukuran gambar terlalu besar. Maksimal ukuran berkas adalah 4,3 MB.";
      showResultState("error");
      return;
    }

    selectedFile = file;
    const url = URL.createObjectURL(file);
    previewImage.src = url;
    previewImage.hidden = false;
    dropzoneContent.hidden = true;
    btnAnalyze.hidden = false;
    showResultState("empty");
  }

  function resetAll() {
    selectedFile = null;
    fileInput.value = "";
    previewImage.hidden = true;
    previewImage.src = "";
    dropzoneContent.hidden = false;
    dropzone.classList.remove("scanning");
    btnAnalyze.hidden = true;
    showResultState("empty");
  }

  const STATUS_LABEL = {
    sehat: "🟢 Daun Sehat",
    perhatian: "🟡 Perlu Perhatian",
    penyakit: "🔴 Terindikasi Penyakit",
  };

  function renderResult(data) {
    resultContent.dataset.level = data.status_level;

    document.getElementById("result-image").src = previewImage.src;
    document.getElementById("result-status-text").textContent =
      STATUS_LABEL[data.status_level] || data.display_name;
    document.getElementById("result-disease-name").textContent = data.display_name;

    const confidenceValue = document.getElementById("confidence-value");
    const confidenceBar = document.getElementById("confidence-bar");
    confidenceValue.textContent = data.confidence.toFixed(1) + "%";
    requestAnimationFrame(() => {
      confidenceBar.style.width = data.confidence + "%";
    });

    document.getElementById("result-description").textContent = data.description;

    const symptomsEl = document.getElementById("result-symptoms");
    symptomsEl.innerHTML = "";
    (data.symptoms || []).forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      symptomsEl.appendChild(li);
    });

    const treatmentEl = document.getElementById("result-treatment");
    treatmentEl.innerHTML = "";
    (data.treatment || []).forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      treatmentEl.appendChild(li);
    });

    showResultState("content");
  }

  async function analyzeImage() {
    if (!selectedFile) return;

    showResultState("loading");
    dropzone.classList.add("scanning");

    const formData = new FormData();
    formData.append("image", selectedFile);

    try {
      const response = await fetch("/api/predict", {
        method: "POST",
        body: formData,
      });

      if (response.status === 413) {
        resultErrorText.textContent =
          "Ukuran gambar terlalu besar. Maksimal ukuran berkas adalah 4,3 MB.";
        showResultState("error");
        return;
      }

      const data = await response.json();

      if (!response.ok || !data.success) {
        let message = data.error || "Terjadi kesalahan saat menganalisis gambar.";
        if (data.debug_detail) {
          message += ` (Detail: ${data.debug_detail})`;
        }
        resultErrorText.textContent = message;
        showResultState("error");
        return;
      }

      renderResult(data);
    } catch (err) {
      resultErrorText.textContent =
        "Tidak dapat terhubung ke server. Silakan coba lagi.";
      showResultState("error");
    } finally {
      dropzone.classList.remove("scanning");
    }
  }

  // Upload via klik / input file
  btnUpload.addEventListener("click", () => fileInput.click());
  dropzone.addEventListener("click", () => {
    if (!selectedFile) fileInput.click();
  });
  dropzone.addEventListener("keydown", (e) => {
    if ((e.key === "Enter" || e.key === " ") && !selectedFile) {
      e.preventDefault();
      fileInput.click();
    }
  });

  fileInput.addEventListener("change", () => {
    if (fileInput.files && fileInput.files[0]) {
      setPreview(fileInput.files[0]);
    }
  });

  // D n drop
  ["dragenter", "dragover"].forEach((evt) => {
    dropzone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropzone.classList.add("dragover");
    });
  });
  ["dragleave", "drop"].forEach((evt) => {
    dropzone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropzone.classList.remove("dragover");
    });
  });
  dropzone.addEventListener("drop", (e) => {
    const file = e.dataTransfer.files && e.dataTransfer.files[0];
    if (file) {
      setPreview(file);
    }
  });

  // Kamera dengan fitur putar kamera depan/belakang
  btnCamera.addEventListener("click", async () => {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      alert("Kamera tidak didukung di perangkat/browser ini.");
      return;
    }

    const currentFacingMode = "environment"; // mprioritas kamera belakang di HP

    async function getCameraStream(facingMode, isSwitching = false) {
      if (isSwitching) {
        return await navigator.mediaDevices.getUserMedia({
          video: { facingMode: { exact: facingMode } },
        });
      }
      try {
        return await navigator.mediaDevices.getUserMedia({
          video: { facingMode: { exact: facingMode } },
        });
      } catch (e) {
        // Fallback otomatis untuk perangkat satu kamera
        return await navigator.mediaDevices.getUserMedia({
          video: true,
        });
      }
    }

    try {
      const initialStream = await getCameraStream(currentFacingMode, false);
      openCameraModal(initialStream, currentFacingMode, getCameraStream);
    } catch (err) {
      alert("Tidak dapat mengakses kamera. Pastikan izin kamera telah diberikan.");
    }
  });

  function openCameraModal(initialStream, initialFacingMode, getCameraStream) {
    let activeStream = initialStream;
    let facingMode = initialFacingMode;

    const overlay = document.createElement("div");
    overlay.className = "camera-modal-overlay";
    overlay.innerHTML = `
      <div class="camera-modal">
        <video autoplay playsinline></video>
        <div class="camera-modal-actions">
          <button type="button" class="btn btn-primary btn-block" id="btn-capture">Ambil Gambar</button>
          <button type="button" class="btn btn-outline btn-block" id="btn-switch-camera">Putar Kamera</button>
          <button type="button" class="btn btn-outline btn-block" id="btn-cancel-camera">Batal</button>
        </div>
      </div>
    `;
    document.body.appendChild(overlay);

    const video = overlay.querySelector("video");
    video.srcObject = activeStream;

    function stopCurrentStream() {
      if (activeStream) {
        activeStream.getTracks().forEach((t) => t.stop());
      }
    }

    function closeModal() {
      stopCurrentStream();
      overlay.remove();
    }

    // tombol ganti kamera depan / belakang
    overlay.querySelector("#btn-switch-camera").addEventListener("click", async () => {
      const targetMode = facingMode === "environment" ? "user" : "environment";
      stopCurrentStream();

      try {
        activeStream = await getCameraStream(targetMode, true);
        facingMode = targetMode;
        video.srcObject = activeStream;
      } catch (err) {
        // Kembali ke kamera awal jika perangkat hanya memiliki satu kamera
        activeStream = await getCameraStream(facingMode, false);
        video.srcObject = activeStream;
        alert("Perangkat ini tidak memiliki kamera kedua.");
      }
    });

    overlay.querySelector("#btn-cancel-camera").addEventListener("click", closeModal);

    overlay.querySelector("#btn-capture").addEventListener("click", () => {
      const canvas = document.getElementById("camera-canvas");
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      canvas.getContext("2d").drawImage(video, 0, 0);

      canvas.toBlob((blob) => {
        const file = new File([blob], "kamera.jpg", { type: "image/jpeg" });
        setPreview(file);
        closeModal();
      }, "image/jpeg");
    });
  }

  // analisis & reset
  btnAnalyze.addEventListener("click", analyzeImage);
  btnReset.addEventListener("click", resetAll);
});
