from django.db import models

class StressCheck(models.Model):
    nama = models.CharField(max_length=100, default='Anonim')
    skor = models.IntegerField()
    kategori = models.CharField(max_length=50)
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama} - {self.kategori} ({self.skor})"
    
class HopeMessage(models.Model):
    pengirim = models.CharField(max_length=50, default='Seseorang yang Peduli')
    pesan = models.TextField(max_length=300)
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pengirim}: {self.pesan[:40]}..."