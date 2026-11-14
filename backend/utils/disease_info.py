"""
Basis data informasi penyakit daun singkong.

PENTING: key di dictionary ini HARUS sama persis dengan Config.CLASS_NAMES
di backend/config.py, karena key inilah yang dipakai untuk mencocokkan
hasil prediksi model dengan konten deskripsi/gejala/penanganan yang tampil
di halaman Demo maupun Informasi.

Catatan untuk pengembang (Bella):
Notebook training menghasilkan 5 kelas: bacterial blight, brown spot,
green mite, healthy, mosaic. Desain Figma awal menuliskan "Cassava Brown
Streak Disease", padahal kelas hasil training adalah "brown spot"
(Cassava Brown Leaf Spot), bukan "Brown Streak Disease" (CBSD).
Konten di bawah ini mengikuti kelas asli model (brown spot) supaya hasil
prediksi backend selalu konsisten dengan tampilan. Jika yang dimaksud
memang CBSD, dataset & model perlu dilatih ulang dengan kelas tersebut.
"""


DISEASE_INFO = {
    "healthy": {
        "display_name": "Daun Sehat",
        "category": "Sehat",
        "status_level": "sehat",
        "icon": "leaf",
        "image": "healthy.png",
        "description": (
            "Daun singkong yang sehat umumnya berwarna hijau merata, memiliki "
            "permukaan daun yang utuh, tidak terdapat bercak, perubahan warna, "
            "maupun kerusakan akibat penyakit atau serangan hama."
        ),
        "symptoms": [
            "Warna daun hijau merata",
            "Permukaan daun bersih tanpa bercak atau mosaik",
            "Bentuk daun normal dan tidak menggulung",
            "Pertumbuhan daun berlangsung dengan baik",
        ],
        "treatment": [
            "Lakukan penyiraman sesuai kebutuhan tanaman",
            "Berikan pupuk secara seimbang sesuai fase pertumbuhan",
            "Pantau kondisi tanaman secara berkala",
            "Buang gulma yang tumbuh di sekitar tanaman",
        ],
        "prevention": [
            "Gunakan stek yang sehat dan bebas penyakit",
            "Jaga kebersihan lahan dan lakukan sanitasi secara rutin",
            "Terapkan rotasi tanaman bila memungkinkan",
        ],
    },

    "mosaic": {
        "display_name": "Cassava Mosaic Disease",
        "category": "Virus",
        "status_level": "penyakit",
        "icon": "virus",
        "image": "mosaic.png",
        "description": (
            "Cassava Mosaic Disease (CMD) merupakan penyakit yang disebabkan "
            "oleh virus dari kelompok Cassava mosaic begomovirus (famili "
            "Geminiviridae). Penyakit ini terutama menyebar melalui kutu kebul "
            "(Bemisia tabaci) dan penggunaan stek yang telah terinfeksi."
        ),
        "symptoms": [
            "Daun menunjukkan pola mosaik hijau muda hingga kekuningan",
            "Daun mengecil, berkerut, atau mengalami perubahan bentuk",
            "Pertumbuhan tanaman menjadi kerdil",
            "Produksi umbi menurun pada serangan berat",
        ],
        "treatment": [
            "Cabut dan musnahkan tanaman yang terinfeksi berat",
            "Gunakan stek sehat untuk penanaman berikutnya",
            "Kendalikan populasi kutu kebul sesuai rekomendasi setempat",
        ],
        "prevention": [
            "Gunakan varietas yang tahan atau toleran terhadap CMD",
            "Lakukan pemantauan rutin terhadap kutu kebul",
            "Hindari penggunaan stek dari tanaman yang terinfeksi",
        ],
    },

    "brown spot": {
        "display_name": "Cassava Brown Leaf Spot",
        "category": "Jamur",
        "status_level": "perhatian",
        "icon": "spot",
        "image": "brown-spot.png",
        "description": (
            "Cassava Brown Leaf Spot disebabkan oleh jamur Cercospora "
            "henningsii. Penyakit ini ditandai dengan munculnya bercak cokelat "
            "pada daun dan umumnya berkembang pada kondisi dengan kelembapan "
            "tinggi."
        ),
        "symptoms": [
            "Bercak cokelat berbentuk bulat atau tidak beraturan",
            "Bagian tengah bercak berwarna abu-abu hingga cokelat muda",
            "Tepi bercak berwarna lebih gelap",
            "Daun tua dapat menguning dan gugur lebih awal",
        ],
        "treatment": [
            "Buang daun yang terinfeksi untuk mengurangi sumber inokulum",
            "Perbaiki sirkulasi udara dengan mengatur jarak tanam",
            "Gunakan fungisida sesuai anjuran apabila serangan cukup berat",
        ],
        "prevention": [
            "Jaga kebersihan lahan dari sisa daun yang terinfeksi",
            "Hindari kelembapan berlebih di area pertanaman",
            "Gunakan bibit yang sehat",
        ],
    },

    "bacterial blight": {
        "display_name": "Cassava Bacterial Blight",
        "category": "Bakteri",
        "status_level": "penyakit",
        "icon": "bacteria",
        "image": "bacterial-blight.png",
        "description": (
            "Cassava Bacterial Blight (CBB) disebabkan oleh bakteri "
            "Xanthomonas phaseoli pv. manihotis (sebelumnya dikenal sebagai "
            "Xanthomonas axonopodis pv. manihotis). Penyakit ini menyerang "
            "daun, batang, dan dapat menyebabkan kematian pucuk."
        ),
        "symptoms": [
            "Bercak berair berbentuk sudut pada daun",
            "Daun layu, mengering, dan gugur",
            "Muncul eksudat berwarna kekuningan pada jaringan yang terinfeksi",
            "Terjadi mati pucuk (dieback) pada serangan berat",
        ],
        "treatment": [
            "Pangkas dan musnahkan bagian tanaman yang terinfeksi",
            "Gunakan stek sehat untuk penanaman berikutnya",
            "Sterilkan alat pertanian setelah digunakan",
        ],
        "prevention": [
            "Gunakan stek bebas penyakit",
            "Lakukan sanitasi lahan secara rutin",
            "Hindari melukai tanaman saat pemeliharaan",
        ],
    },
    "green mite": {
        "display_name": "Cassava Green Mite",
        "category": "Tungau",
        "status_level": "perhatian",
        "icon": "mite",
        "image": "green-mite.png",
        "description": (
            "Cassava Green Mite adalah hama tungau "
            "(Mononychellus tanajoa) berukuran sangat kecil " 
            "yang menyerang permukaan bawah daun dengan menghisap " 
            "cairan sel tanaman sehingga menghambat "
            "pertumbuhan tanaman"
        ),
        "symptoms": [
            "Muncul bintik-bintik kuning pada daun",
            "Daun muda mengerut dan mengecil",
            "Daun tampak kusam atau berwarna perunggu",
            "Pertumbuhan pucuk terhambat pada serangan berat",
        ],
        "treatment": [
            "Gunakan akarisida sesuai anjuran bila populasi tungau tinggi",
            "Manfaatkan musuh alami seperti predator tungau (Typhlodromalus sp.)",
            "Jaga kelembapan tanaman karena tungau berkembang pesat pada kondisi kering",
            "Pangkas bagian tanaman yang mengalami serangan berat",
        ],
        "prevention": [
            "Lakukan pemantauan secara rutin terutama saat musim kemarau",
            "Jaga kondisi tanaman tetap sehat melalui pemeliharaan yang baik",
            "Gunakan varietas yang lebih toleran terhadap serangan tungau",
        ],
    },
}
