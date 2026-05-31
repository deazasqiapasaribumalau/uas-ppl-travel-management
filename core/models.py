from django.db import models

class Artikel(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True, null=True)
    kategori = models.CharField(max_length=100, choices=[('Haji', 'Paket Haji'), ('Umrah', 'Paket Umrah'), ('Tips', 'Tips & Informasi')])
    konten = models.TextField()
    harga_mulai = models.IntegerField(help_text="Dalam Rupiah, isi 0 jika hanya informasi biasa")
    tanggal_dibuat = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.kategori}] {self.judul}"

    class Meta:
        verbose_name_plural = "Daftar Artikel & Paket Travel"