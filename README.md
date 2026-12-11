# 🌿 Zencare — Ruang Aman Pemantauan Stres & Relaksasi

> *"Don't give up, you're doing the best you can."*

**Zencare** adalah platform web dukungan kesehatan mental berbasis **Django** dengan desain *dark mode* yang tenang dan minimalis. Dibangun sebagai ruang aman tanpa penghakiman untuk membantu pengguna mengevaluasi tingkat stres, melepaskan beban pikiran, serta menemukan penguatan di saat-saat berat.

---

## ✨ Fitur Utama

* **📊 Deteksi Tingkat Stres**
  Kuesioner singkat berbasis skala psikologis untuk mengukur beban pikiran dan mengklasifikasikan kondisi ke dalam kategori *Stres Ringan*, *Stres Sedang*, atau *Stres Berat*, lengkap dengan saran tindakan dan penyimpanan riwayat ke database.
* **🧘 Ruang Relaksasi & Pernapasan (4-7-8)**
  Panduan latihan pernapasan interaktif untuk meredakan kecemasan dan ketegangan fisik secara cepat.
* **🗑️ Worry Shredder**
  Ruang pelepasan emosi privat untuk menuliskan keluh kesah dan menghancurkannya secara permanen tanpa disimpan ke database maupun server mana pun.
* **💌 Hope Wall ("Want to feel good?")**
  Dinding pesan penyemangat anonim dari sesama pejuang, dilengkapi tombol acak *Want to feel good?* serta ruang terpisah untuk menuliskan kalimat penguat bagi orang lain.
* **🎧 Floating Dark Ambient Player**
  Pemutar musik latar *dark ambient* melayang di seluruh halaman dengan penyimpanan status pemutaran (*session persistence*) saat berpindah halaman.
* **🆘 Direktori Bantuan Profesional Indonesia**
  Akses cepat ke layanan konseling dan darurat resmi di Indonesia (SEJIWA Kemenkes, HIMPSI, Into The Light ID, dan layanan darurat 119 ext. 8).

---

## 🛠️ Tech Stack

* **Backend:** Python 3, Django 4.2
* **Database:** SQLite3
* **Frontend:** HTML5, CSS3 (Glassmorphism & Dark UI), Bootstrap 5, Vanilla JavaScript
* **Deployment Target:** PythonAnywhere

---

## 📂 Struktur Proyek

```text
ZenCare/
├── core/                   # Aplikasi utama (models, views, admin)
├── static/                 # Aset statis (CSS, JS, gambar, audio dark ambient)
├── templates/              # Template HTML (base, index, deteksi, relax, hope_wall, kirim_hope)
├── zencare_project/        # Konfigurasi proyek Django (settings, urls, wsgi)
├── db.sqlite3              # Database lokal SQLite
├── manage.py               # Utilitas command-line Django
└── requirements.txt        # Daftar dependensi Python
```

### 🚀 Cara Menjalankan di Lokal
1. `git clone [https://github.com/FannKyoo/ZenCare.git](https://github.com/FannKyoo/ZenCare.git)`
2. `cd ZenCare`
3. `python3 -m venv venv`
4. `source venv/bin/activate`
5. `pip install -r requirements.txt`
6. `python3 manage.py migrate`
7. `python3 manage.py runserver`

⚠️ Disclaimer
Zencare dirancang sebagai alat bantu refleksi diri dan relaksasi ringan, bukan pengganti diagnosis maupun penanganan medis/psikologis profesional. Jika kamu atau orang terdekat sedang mengalami krisis kesehatan mental, segera hubungi layanan darurat 119 ext. 8 atau tenaga profesional terdekat.

Dibuat dengan sepenuh hati oleh Fann (FannShade) — 2026.