## Menjalankan di Lokal (VS Code)

```bash
# 1. Buat virtual environment
python -m venv venv atau py -3.11 -m venv venv

venv\Scripts\activate  atau .\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate   # macOS/Linux

# 2. install dependencies
pip install -r requirements.txt

# 3. Letakkan file model hasil training
  #Salin best_model.pth ke folder models/

# 4.jalankan server
python run.py
```

Buka `http://127.0.0.1:5000` di browser.

