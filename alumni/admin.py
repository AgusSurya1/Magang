from django.contrib import admin
from .models import Alumni

# Cara sederhana:
# admin.site.register(Alumni)

# Cara profesional (agar data bisa dicari & difilter):
@admin.register(Alumni)
class AlumniAdmin(admin.ModelAdmin):
    list_display = ('nama_lengkap', 'email', 'perusahaan_saat_ini', 'posisi_jabatan')
    search_fields = ('nama_lengkap', 'email', 'perusahaan_saat_ini')
    list_filter = ('bersedia_dipublikasi',)