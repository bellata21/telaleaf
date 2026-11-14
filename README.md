# TelaLeaf

**TelaLeaf** adalah aplikasi berbasis web untuk mendeteksi penyakit daun singkong menggunakan Deep Learning dengan arsitektur **MobileViTv2**.

## Fitur

- Deteksi penyakit daun singkong melalui unggah gambar.
- Pengambilan gambar langsung menggunakan kamera.
- Menampilkan hasil prediksi dan tingkat kepercayaan model.
- Informasi gejala dan penanganan penyakit daun singkong.
- Panduan penggunaan gambar untuk mendapatkan hasil deteksi yang optimal.

## Kategori Klasifikasi

Model dilatih untuk mengenali lima kategori:

1. Bacterial Blight
2. Brown Spot
3. Green Mite
4. Healthy
5. Mosaic

## Teknologi

- Python
- Flask
- PyTorch
- timm (MobileViTv2)
- HTML, CSS, JavaScript

## Instalasi dan Menjalankan Aplikasi

**1. Clone repository**

```bash
git clone <URL-REPOSITORY>
cd telaleaf
```

**2. Buat virtual environment**

```bash
py -3.11 -m venv venv
```

**3. Aktifkan virtual environment**

Windows:

```bash
.\venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Siapkan model**

Letakkan file `best_model.pth` di dalam folder `models/`.

**6. Jalankan aplikasi**

```bash
python run.py
```

Buka browser dan akses:

```text
http://127.0.0.1:5000
```

## Struktur Repository

```text
telaleaf/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── model/
│   └── utils/
├── models/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── templates/
├── run.py
├── requirements.txt
└── README.md
```


## Catatan

- Python 3.11 direkomendasikan untuk menjalankan aplikasi.
- File model `best_model.pth` diperlukan untuk menggunakan fitur deteksi.
- Nama kelas mengikuti kategori pada dataset pelatihan. 
