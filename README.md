# 🌿 Zencare — Ruang Aman Pemantauan Stres, Refleksi & Relaksasi

> *"Don't give up, you're doing the best you can."*

**Zencare** adalah platform web dukungan kesehatan mental berbasis **Django** dengan antarmuka *dark mode glassmorphism* yang tenang dan minimalis. Dirancang sebagai ruang aman tanpa penghakiman untuk membantu pengguna mengevaluasi tingkat stres, memantau pola emosi harian, menulis refleksi privat, serta menemukan penguatan di saat-saat berat.

---

## ✨ Fitur Utama

* **👋 Daily Mood Check-in (*"How are you feeling today?"*)**
  Sambutan hangat saat pertama kali membuka platform untuk mengenali suasana hati saat ini (*Happy, Calm, Okay, Sad, Stressed, Tired*), lengkap dengan respons validasi empatik, rekomendasi fitur yang sesuai, serta sinkronisasi otomatis ke kalender emosi.
* **📅 My Space: Mood Tracker & Personal Insight**
  * **Kalender Emosi Bulanan:** Pencatatan suasana hati harian interaktif langsung di perangkat pengguna.
  * **Personal Insight Dashboard:** Ringkasan pola emosi mingguan (*Weekly Summary*), grafik batang 7 hari terakhir (*Mood Graph*), dan kutipan refleksi harian dinamis (*Today Reflection*).
* **📓 Digital Diary & Refleksi Privat**
  Ruang jurnal terstruktur dengan pilihan *mood*, skala **Energy (1–10)** & **Stress (1–10)**, *tags*, pemantauan topik (*Standing Topics*), serta pertanyaan refleksi terpandu (*Guided Reflection*). Seluruh data tersimpan 100% privat di `localStorage` browser pengguna dan dilengkapi fitur **Backup (.json)** serta **Hapus Permanen**.
* **📊 Deteksi Tingkat Stres**
  Kuesioner singkat berbasis skala psikologis untuk mengukur beban pikiran dan mengklasifikasikan kondisi ke dalam kategori *Stres Ringan*, *Stres Sedang*, atau *Stres Berat*, lengkap dengan saran tindakan dan penyimpanan riwayat ke database.
* **🧘 Ruang Relaksasi & Pernapasan (4-7-8)**
  Panduan latihan pernapasan interaktif untuk meredakan kecemasan dan ketegangan fisik secara cepat.
* **🗑️ Worry Shredder**
  Ruang pelepasan emosi privat untuk menuliskan keluh kesah dan menghancurkannya secara permanen tanpa disimpan ke database maupun server mana pun.
* **💌 Hope Wall (*"Want to feel good?"*)**
  Dinding pesan penyemangat anonim dari sesama pejuang, dilengkapi tombol acak *Want to feel good?* serta halaman terpisah untuk menuliskan kalimat penguat bagi orang lain.
* **📚 Mental Health Knowledge Center (Edukasi)**
  Pusat panduan praktis mengenai perbedaan psikolog dan psikiater, teknik *grounding* 5-4-3-2-1, akses layanan konseling terjangkau/BPJS, cara mendampingi orang terdekat, serta tombol panggilan darurat krisis.
* **🎧 Floating Dark Ambient Player**
  Pemutar musik latar *dark ambient* melayang di seluruh halaman dengan penyimpanan status pemutaran (*session persistence*) saat berpindah halaman.

---

## 🛠️ Tech Stack

* **Backend:** Python 3, Django 4.2
* **Database & Penyimpanan:** SQLite3 (Hope Wall & Riwayat Tes Stres) + Browser `localStorage` (Jurnal & Mood Tracker Privat)
* **Frontend:** HTML5, CSS3 (Glassmorphism & Dark UI), Bootstrap 5, Vanilla JavaScript
* **Deployment:** PythonAnywhere (`https://zencare.pythonanywhere.com`)

---

## 📂 Struktur Proyek

```text
ZenCare/
├── core/                   # Aplikasi utama (models, views, admin)
├── static/                 # Aset statis (CSS, JS, gambar, audio dark ambient)
├── templates/              # Template HTML
│   ├── base.html           # Kerangka utama, navbar & floating audio player
│   ├── index.html          # Beranda, showcase fitur & modal mood check-in
│   ├── deteksi.html        # Kuesioner deteksi tingkat stres
│   ├── relax.html          # Panduan pernapasan 4-7-8 & Worry Shredder
│   ├── hope_wall.html      # Dinding pesan penyemangat
│   ├── kirim_hope.html     # Halaman formulir kirim pesan kekuatan
│   ├── my_space.html       # Kalender Mood Tracker & Personal Insight
│   ├── digital_diary.html  # Jurnal harian terstruktur & backup JSON
│   └── knowledge_center.html # Pusat edukasi & panduan kesehatan mental
├── zencare_project/        # Konfigurasi proyek Django (settings, urls, wsgi)
├── db.sqlite3              # Database SQLite
├── manage.py               # Utilitas command-line Django
├── README.md               # Dokumentasi proyek
└── requirements.txt        # Daftar dependensi Python
```

### 🚀 Cara Menjalankan di Lokal
1. `git clone https://github.com/FannKyoo/ZenCare.git`
2. `cd ZenCare`
3. `python3 -m venv venv`
4. `source venv/bin/activate`
5. `pip install -r requirements.txt`
6. `python3 manage.py migrate`
7. `python3 manage.py runserver`

⚠️ Disclaimer
Zencare dirancang sebagai alat bantu refleksi diri dan relaksasi ringan, bukan pengganti diagnosis maupun penanganan medis/psikologis profesional. Jika kamu atau orang terdekat sedang mengalami krisis kesehatan mental, segera hubungi layanan darurat 119 ext. 8 atau tenaga profesional terdekat.

Dibuat dengan sepenuh hati oleh Fann, untuk siapa pun yang sedang berjuang menemukan kembali ketenangan dalam dirinya — 2026.