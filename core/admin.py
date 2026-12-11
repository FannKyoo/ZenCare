from django.contrib import admin
from .models import StressCheck, HopeMessage

@admin.register(StressCheck)
class StressCheckAdmin(admin.ModelAdmin):
    list_display = ('nama', 'skor', 'kategori', 'tanggal')
    list_filter = ('kategori', 'tanggal')

@admin.register(HopeMessage)
class HopeMessageAdmin(admin.ModelAdmin):
    list_display = ('pengirim', 'pesan', 'tanggal')
    search_fields = ('pesan', 'pengirim')