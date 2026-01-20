from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Alumni, Informasi
from django.contrib import messages
from openpyxl import Workbook # Untuk Excel
from reportlab.pdfgen import canvas # Untuk PDF
from reportlab.lib.pagesizes import letter
from django.shortcuts import get_object_or_404
from openpyxl.drawing.image import Image as OpenpyxlImage
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

# 1. Halaman Pendaftaran
def pendaftaran(request):
    if request.method == "POST":
        try:
            Alumni.objects.create(
                nama_lengkap=request.POST['nama'],
                email=request.POST['email'],
                nomor_hp=request.POST['hp'],
                foto_diri=request.FILES['foto'],
                perusahaan_saat_ini=request.POST['perusahaan'],
                posisi_jabatan=request.POST['jabatan'],
                email_perusahaan=request.POST.get('email_kantor'), # Gunakan .get
                kontak_hrd=request.POST.get('hrd'),               # Gunakan .get
                testimoni=request.POST['testimoni'],
                bersedia_dipublikasi='publikasi' in request.POST
            )
            messages.success(request, "Pendaftaran Alumni Berhasil!")
        except Exception as e:
            messages.error(request, f"Terjadi kesalahan: {e}")
        return redirect('pendaftaran')
    return render(request, 'daftar.html')

# 2. Halaman Pencarian & List
@login_required(login_url='/admin/login/')
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "Anda tidak memiliki akses ke halaman ini.")
        return redirect('pendaftaran')
    query = request.GET.get('q')
    if query:
        # Mencari di berbagai kolom sekaligus
        alumni_list = Alumni.objects.filter(nama_lengkap__icontains=query) | \
                      Alumni.objects.filter(perusahaan_saat_ini__icontains=query)
    else:
        alumni_list = Alumni.objects.all().order_by('-tanggal_daftar')
    
    return render(request, 'dashboard.html', {'alumni': alumni_list, 'query': query})

# 3. Export Excel
def export_excel(request):
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="data_alumni_lengkap.xlsx"'
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Data Alumni"

    # Header Tabel
    headers = ['Foto', 'Nama Lengkap', 'Email Pribadi', 'Perusahaan', 'Jabatan', 'Email Kantor', 'Kontak HRD']
    ws.append(headers)

    # Atur lebar kolom agar rapi
    ws.column_dimensions['A'].width = 15  # Kolom Foto
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['D'].width = 25

    for index, a in enumerate(Alumni.objects.all(), start=2):
        # Isi data teks
        ws.append([
            "", # Kosongkan kolom A untuk gambar
            a.nama_lengkap,
            a.email,
            a.perusahaan_saat_ini,
            a.posisi_jabatan,
            a.email_perusahaan if a.email_perusahaan else "-",
            a.kontak_hrd if a.kontak_hrd else "-"
        ])

        # Sisipkan Gambar ke Kolom A
        if a.foto_diri:
            img_path = a.foto_diri.path
            if os.path.exists(img_path):
                img = OpenpyxlImage(img_path)
                # Resize gambar agar pas di sel (sekitar 60x60 pixel)
                img.width = 60
                img.height = 60
                ws.add_image(img, f'A{index}')
                ws.row_dimensions[index].height = 50 # Tinggikan baris agar gambar tidak tumpang tindih

    wb.save(response)
    return response

# 4. Export PDF
def export_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="laporan_alumni.pdf"'
    
    # Inisialisasi PDF
    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4
    
    p.setFont("Helvetica-Bold", 16)
    p.drawCentredString(width/2, height - 50, "LAPORAN DATA ALUMNI & RELASI PERUSAHAAN")
    
    y = height - 100
    p.setFont("Helvetica", 10)

    for a in Alumni.objects.all():
        if y < 150: # Jika halaman penuh, buat halaman baru
            p.showPage()
            y = height - 50
            p.setFont("Helvetica", 10)

        # Gambar Foto Alumni (PDF)
        if a.foto_diri:
            img_path = a.foto_diri.path
            if os.path.exists(img_path):
                p.drawImage(img_path, 50, y - 40, width=50, height=50)

        # Detail Data di samping Foto
        p.setFont("Helvetica-Bold", 11)
        p.drawString(110, y, f"Nama: {a.nama_lengkap}")
        p.setFont("Helvetica", 10)
        p.drawString(110, y - 15, f"Perusahaan: {a.perusahaan_saat_ini} ({a.posisi_jabatan})")
        p.drawString(110, y - 30, f"Email Kantor: {a.email_perusahaan if a.email_perusahaan else '-'}")
        p.drawString(110, y - 45, f"Kontak HRD: {a.kontak_hrd if a.kontak_hrd else '-'}")
        
        y -= 80 # Jarak antar baris alumni
        p.line(50, y + 10, width - 50, y + 10) # Garis pemisah

    p.showPage()
    p.save()
    return response

# 5. Hapus Data Alumni
@login_required(login_url='/admin/login/')
def hapus_alumni(request, id):
    if not request.user.is_staff:
        return redirect('pendaftaran')
    alumni = get_object_or_404(Alumni, id=id)
    nama = alumni.nama_lengkap
    alumni.delete()
    messages.success(request, f"Data alumni {nama} berhasil dihapus.")
    return redirect('admin_dashboard')

# informasi
def home(request):
    # Perbaikan: Ganti 'order_id' menjadi 'order_by'
    # Tambahkan [:3] di akhir untuk membatasi maksimal 3 data
    lowongan_home = Informasi.objects.filter(kategori='loker').order_by('-tanggal_posting')[:3]
    
    # Ambil kategori berita/informasi (sesuaikan dengan kategori di database Anda)
    # berita_home = Informasi.objects.filter(kategori='berita').order_by('-tanggal_posting')[:3]
    informasi = Informasi.objects.exclude(kategori='berita').order_by('-tanggal_posting')[:3]
    
    context = {
        'lowongan': lowongan_home,
        # 'berita': berita_home,
        'informasi': informasi
    }
    return render(request, 'home.html', context)

def semua_lowongan(request):
    query = request.GET.get('search')
    if query:
        lowongan_list = Informasi.objects.filter(kategori='loker', judul__icontains=query).order_by('-tanggal_posting')
    else:
        lowongan_list = Informasi.objects.filter(kategori='loker').order_by('-tanggal_posting')

    # Tentukan berapa data per halaman (contoh: 5 data)
    paginator = Paginator(lowongan_list, 5) 
    page_number = request.GET.get('page')
    lowongan = paginator.get_page(page_number)

    return render(request, 'semua_lowongan.html', {'lowongan': lowongan, 'query': query})

def semua_informasi(request):
    query = request.GET.get('search')
    kategori_filter = request.GET.get('kategori')
    
    # Ambil semua data informasi (kecuali kategori loker)
    informasi_list = Informasi.objects.exclude(kategori='loker')
    
    # Filter Nama/Judul jika ada
    if query:
        informasi_list = informasi_list.filter(judul__icontains=query)
    
    # Filter Kategori jika dipilih
    if kategori_filter:
        informasi_list = informasi_list.filter(kategori=kategori_filter)
        
    informasi_list = informasi_list.order_by('-tanggal_posting')

    # Pagination: Menampilkan 5 data per halaman
    paginator = Paginator(informasi_list, 5)
    page_number = request.GET.get('page')
    informasi = paginator.get_page(page_number)
    
    context = {
        'informasi': informasi,
        'query': query,
        'kategori_aktif': kategori_filter
    }
    return render(request, 'semua_informasi.html', context)