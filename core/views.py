import random
from django.shortcuts import render, redirect
from .models import StressCheck, HopeMessage

def home(request):
    return render(request, 'index.html')

def relax(request):
    return render(request, 'relax.html')

def deteksi_stres(request):
    hasil = None
    if request.method == 'POST':
        nama = request.POST.get('nama', '').strip() or 'Anonim'
        # Ambil nilai dari 5 pertanyaan (masing-masing bernilai 0 - 4)
        q1 = int(request.POST.get('q1', 0))
        q2 = int(request.POST.get('q2', 0))
        q3 = int(request.POST.get('q3', 0))
        q4 = int(request.POST.get('q4', 0))
        q5 = int(request.POST.get('q5', 0))

        total_skor = q1 + q2 + q3 + q4 + q5

        if total_skor <= 6:
            kategori = 'Stres Ringan'
            warna = 'success'
            saran = 'Kondisi mentalmu tergolong stabil dan terkendali. Pertahankan pola istirahat yang cukup dan tetap luangkan waktu untuk hal-hal yang kamu sukai.'
        elif total_skor <= 13:
            kategori = 'Stres Sedang'
            warna = 'warning'
            saran = 'Kamu mulai merasakan tekanan yang cukup membebani pikiran. Cobalah mengambil jeda sejenak, atur ulang prioritas, dan gunakan fitur Pernapasan 4-7-8 di Ruang Relaksasi.'
        else:
            kategori = 'Stres Berat'
            warna = 'danger'
            saran = 'Beban pikiranmu saat ini cukup tinggi. Jangan dipendam sendirian—luapkan lewat Worry Shredder, istirahatkan diri dari layar, atau pertimbangkan bercerita dengan konselor profesional.'

        # Simpan ke database
        StressCheck.objects.create(
            nama=nama,
            skor=total_skor,
            kategori=kategori
        )

        hasil = {
            'nama': nama,
            'skor': total_skor,
            'kategori': kategori,
            'warna': warna,
            'saran': saran
        }

    return render(request, 'deteksi.html', {'hasil': hasil})

def hope_wall(request):
    pesan_bawaan = [
        {"pengirim": "Teman Seperjalanan", "pesan": "Kamu sudah bertahan sejauh ini melewati hari-hari terberatmu. Pelan-pelan saja, nggak apa-apa kalau hari ini cuma sanggup bernapas dan beristirahat."},
        {"pengirim": "Anonim", "pesan": "Badai di kepalamu pasti akan reda. Dunia ini masih butuh kehadiranmu, meski hari ini rasanya berat sekali."},
        {"pengirim": "Pejuang Malam", "pesan": "Jangan terlalu keras pada dirimu sendiri. Kamu berhak mendapatkan ketenangan dan waktu untuk pulih."},
        {"pengirim": "Seseorang di Ujung Sana", "pesan": "Kalau hari ini terasa mustahil dijalani, jalani saja satu jam demi satu jam. Kamu nggak sendirian."},
        {"pengirim": "Penjaga Harapan", "pesan": "Istirahat bukan berarti menyerah. Bahkan mesin terkuat pun butuh jeda agar tidak terbakar habis."},
        {"pengirim": "Anonim", "pesan": "Perasaan hampa atau sedih yang kamu rasakan sekarang itu nyata, dan wajar kalau kamu lelah. Ambil segelas air hangat, tarik napas pelan."},
        {"pengirim": "Saudara Setanah Air", "pesan": "Kamu tidak harus selalu terlihat kuat di depan semua orang. Di ruang ini, kamu bebas merasa lelah tanpa dihakimi."},
        {"pengirim": "Pengelana Senyap", "pesan": "Langkah kecil hari ini—sekadar bangun dari tempat tidur atau makan tepat waktu—tetaplah sebuah kemenangan yang patut dirayakan."},
        {"pengirim": "Teman Bercerita", "pesan": "Pikiranmu mungkin sedang membisikkan hal-hal gelap sekarang, tapi ingat: pikiran bukanlah fakta. Kamu jauh lebih berharga dari yang kamu kira."},
        {"pengirim": "Seseorang yang Peduli", "pesan": "Terima kasih sudah memilih untuk bertahan sampai detik ini. Peluk jauh dari layar ini untukmu."}
    ]

    semua_pesan_db = list(HopeMessage.objects.all().order_by('-tanggal'))
    gabungan_pesan = [{"pengirim": m.pengirim, "pesan": m.pesan} for m in semua_pesan_db] + pesan_bawaan

    # Pilih 1 pesan acak untuk kartu spotlight paling atas
    pesan_terpilih = random.choice(gabungan_pesan)

    context = {
        'pesan_terpilih': pesan_terpilih,
        'semua_pesan': gabungan_pesan,  # Kirim seluruh daftar pesan untuk disusun ke bawah
    }
    return render(request, 'hope_wall.html', context)


def kirim_hope(request):
    status_kirim = None

    if request.method == 'POST':
        pengirim = request.POST.get('pengirim', '').strip() or 'Anonim'
        pesan = request.POST.get('pesan', '').strip()

        kata_terlarang = ['bodoh', 'goblok', 'anjing', 'bangsat', 'mati aja', 'bunuh']
        if pesan and not any(kata in pesan.lower() for kata in kata_terlarang):
            HopeMessage.objects.create(pengirim=pengirim, pesan=pesan)
            return redirect('hope_wall')
        else:
            status_kirim = 'gagal'

    return render(request, 'kirim_hope.html', {'status_kirim': status_kirim})

def my_space(request):
    return render(request, 'my_space.html')

def knowledge_center(request):
    return render(request, 'knowledge_center.html')

def digital_diary(request):
    return render(request, 'digital_diary.html')

def worry_shredder(request):
    return render(request, 'worry_shredder.html')