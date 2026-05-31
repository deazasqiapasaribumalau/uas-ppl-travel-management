from django.shortcuts import render
from .models import Artikel

def landing_page(request):
    semua_artikel = Artikel.objects.all().order_by('-tanggal_dibuat')
    return render(request, 'core/landing.html', {'artikel_list': semua_artikel})