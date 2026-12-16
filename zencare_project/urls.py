from django.contrib import admin
from django.urls import path
from core.views import home, relax, deteksi_stres, hope_wall, kirim_hope, my_space, knowledge_center, digital_diary, worry_shredder

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('relaksasi/', relax, name='relax'),
    path('worry-shredder/', worry_shredder, name='worry_shredder'),
    path('deteksi/', deteksi_stres, name='deteksi'),
    path('hope-wall/', hope_wall, name='hope_wall'),
    path('hope-wall/kirim/', kirim_hope, name='kirim_hope'),
    path('my-space/', my_space, name='my_space'),
    path('edukasi/', knowledge_center, name='knowledge_center'),
    path('diary/', digital_diary, name='digital_diary'),
]