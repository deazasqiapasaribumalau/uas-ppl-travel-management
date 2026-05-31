# Portal Manajemen Informasi Travel (UAS Proyek Perangkat Lunak 2026) 🚀
> Nama: Dea Zasqia P. Malau  
> Kelas: Proyek Perangkat Lunak - A  

---

## 💻 Deskripsi Aplikasi
Sistem web portal informasi travel haji dan umrah terintegrasi yang memiliki pembagian hak akses berlapis. Memisahkan antara halaman publik interaktif (Landing Page Premium) dengan sistem pengelolaan pangkalan data internal berbasis dashboard terproteksi enkripsi session.

## 🛠️ Teknologi & Arsitektur yang Digunakan
* **Core Framework:** Django v5.x (Python-based Enterprise Framework)
* **Arsitektur Desain:** MTV (Model-Template-View) Pattern
* **Database Engine:** SQLite 3 (Relational Database Management System)
* **Frontend UI Framework:** Twitter Bootstrap v5.3 (Premium Emerald & Luxury Gold Theme Custom Integration)
* **Authentication Method:** Django Session-Based Authentication Token Middleware

## 📁 Struktur Direktori Utama
* `travel_project/` : Folder konfigurasi sistem utama dan routing global.
* `core/` : Direktori inti aplikasi berisi logika models, views, dan template HTML.
* `manage.py` : Berkas manajemen skrip eksekusi command line Django.

## 📌 Fitur Utama Aplikasi
1. **Halaman Publik (Public User Layer):** Berfungsi menampilkan katalog informasi penawaran paket perjalanan ibadah, bersifat open-access tanpa autentikasi login dengan visual mewah.
2. **Dashboard Admin Layer (Terproteksi):** Sistem administratif berfitur keamanan tinggi untuk melakukan operasi database **CRUD** menyeluruh (Create, Read, Update, Delete) pada entitas data artikel/paket travel.