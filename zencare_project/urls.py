from django.contrib import admin
from django.urls import path
from core.views import home, relax, deteksi_stres, hope_wall, kirim_hope

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('relaksasi/', relax, name='relax'),
    path('deteksi/', deteksi_stres, name='deteksi'),
    path('hope-wall/', hope_wall, name='hope_wall'),
    path('hope-wall/kirim/', kirim_hope, name='kirim_hope'),
]