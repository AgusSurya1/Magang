from django.db import models

class Informasi(models.Model):
    KATEGORI_CHOICES = [
        ('loker', 'Lowongan Kerja'),
        ('kampus', 'Info Kampus'),
        ('event', 'Event & Webinar'),
        ('prestasi', 'Prestasi Alumni'),
    ]
    judul = models.CharField(max_length=200)
    kategori = models.CharField(max_length=10, choices=KATEGORI_CHOICES, default='kampus')
    isi_konten = models.TextField()
    gambar = models.ImageField(upload_to='info_gambar/', null=True, blank=True)
    link_eksternal = models.URLField(blank=True)
    tanggal_posting = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.judul

class Alumni(models.Model):
    nama_lengkap = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    nomor_hp = models.CharField(max_length=15)
    foto_diri = models.ImageField(upload_to='foto_alumni/')
    perusahaan_saat_ini = models.CharField(max_length=255)
    posisi_jabatan = models.CharField(max_length=100)
    email_perusahaan = models.EmailField(null=True, blank=True)
    kontak_hrd = models.CharField(max_length=20, null=True, blank=True)
    testimoni = models.TextField()
    bersedia_dipublikasi = models.BooleanField(default=False)
    tanggal_daftar = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_lengkap