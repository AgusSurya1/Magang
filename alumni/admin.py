from django.contrib import admin
from .models import Alumni, Informasi
from django.utils.html import format_html

# Pendaftaran Model Alumni
@admin.register(Alumni)
class AlumniAdmin(admin.ModelAdmin):
    # Menampilkan kolom-kolom penting di tabel daftar
    list_display = ('tampilkan_foto', 'nama_lengkap', 'perusahaan_saat_ini', 'posisi_jabatan', 'bersedia_dipublikasi', 'tanggal_daftar')
    
    # Menambahkan fitur pencarian berdasarkan nama, email, dan perusahaan
    search_fields = ('nama_lengkap', 'email', 'perusahaan_saat_ini', 'posisi_jabatan')
    
    # Menambahkan filter di samping kanan
    list_filter = ('bersedia_dipublikasi', 'tanggal_daftar')
    
    # Mengatur kolom mana yang bisa diklik untuk edit
    list_display_links = ('tampilkan_foto', 'nama_lengkap')
    
    # Menampilkan pratinjau foto diri di halaman daftar
    def tampilkan_foto(self, obj):
        if obj.foto_diri:
            return format_html('<img src="{}" style="width: 45px; height: 45px; border-radius: 5px; object-fit: cover;" />', obj.foto_diri.url)
        return "-"
    tampilkan_foto.short_description = 'Foto'

# Pendaftaran Model Informasi (Lowongan Kerja & Berita)
@admin.register(Informasi)
class InformasiAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kategori', 'tanggal_posting', 'tampilkan_gambar')
    list_filter = ('kategori', 'tanggal_posting')
    search_fields = ('judul', 'isi_konten')
    
    # Fitur agar kategori bisa langsung diubah di tabel daftar tanpa buka form edit
    list_editable = ('kategori',)

    def tampilkan_gambar(self, obj):
        if obj.gambar:
            return format_html('<img src="{}" style="width: 60px; height: 40px; border-radius: 3px; object-fit: cover;" />', obj.gambar.url)
        return "No Image"
    tampilkan_gambar.short_description = 'Thumbnail'