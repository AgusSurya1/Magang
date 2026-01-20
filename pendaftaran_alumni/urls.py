"""
URL configuration for pendaftaran_alumni project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from alumni import views
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
   path('admin/', admin.site.urls),
    path('', views.home, name='home'), # Halaman depan/Informasi
    path('daftar/', views.pendaftaran, name='pendaftaran'), # Form pendaftaran
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'), # Tabel data admin
    path('hapus/<int:id>/', views.hapus_alumni, name='hapus_alumni'),
    path('export/excel/', views.export_excel, name='export_excel'),
    path('export/pdf/', views.export_pdf, name='export_pdf'),
    path('hapus/<int:id>/', views.hapus_alumni, name='hapus_alumni'),
    path('lowongan/', views.semua_lowongan, name='semua_lowongan'),
    path('informasi/', views.semua_informasi, name='semua_informasi'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)