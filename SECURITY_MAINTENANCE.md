# 🔐 Security & Maintenance untuk Absensi Kantor

## Keamanan (Security)

### 1. Password Admin
- **JANGAN gunakan**: `admin123` (default)
- **Gunakan**: Password minimal 12 karakter, kombinasi huruf+angka+simbol
- **Contoh**: `Kantor2024!Absen@`
- **Set di Render**: Environment Variables → `ADMIN_PASSWORD`

### 2. Akses Publik
- URL di Render bersifat **publik** siapa saja bisa akses
- Silakan share link `/attend` ke karyawan (user page aman)
- **JANGAN share** link `/login` ke public
- Hanya admin yang perlu tahu password

### 3. Database Backup
- Download `attendance.db` setiap bulan
- Di Render, perlu manual export (atau upgrade ke PostgreSQL)
- Simpan backup di local storage

### 4. Audit & Monitoring
- Cek attendance report bulanan
- Monitor jika ada aktivitas mencurigakan
- Render dashboard otomatis catat semua akses

---

## Maintenance (Perawatan)

### Mingguan
- ✅ Buka aplikasi di Render, pastikan running
- ✅ Cek dashboard admin, absensi terekam normal

### Bulanan
- ✅ Export data ke CSV/Excel
- ✅ Backup `attendance.db` ke local
- ✅ Review absensi, hapus data dubious (jika ada)
- ✅ Cek error log di Render dashboard

### Tahunan
- ✅ Update dependencies di `requirements.txt`
- ✅ Review password admin, ganti jika diperlukan
- ✅ Pertimbangkan upgrade ke database PostgreSQL

---

## Update & Patch

### Jika Ada Bug
1. Edit file di laptop Anda
2. Test local: `python app.py`
3. Push ke GitHub: `git push`
4. Render otomatis deploy dalam 2-5 menit

### Contoh Update Umum
- Tambah fitur baru
- Fix bug
- Update password admin
- Ganti styling UI

---

## Troubleshooting Production

### QR Code tidak muncul
- Refresh halaman (Ctrl+F5)
- Render cache browser lama

### Data tidak terekam
- Cek koneksi internet
- Reload halaman
- Lihat Render logs

### Admin tidak bisa login
- Cek password (case-sensitive)
- Pastikan `ADMIN_PASSWORD` di Render set dengan benar
- Tunggu ~1 menit setelah update variable

### Performance lambat
- Render free tier mungkin sleep jika tidak diakses 15 menit
- First request akan startup ~30 detik
- Upgrade ke paid plan jika sering diakses

---

## Rekomendasi Tambahan

### Untuk Kantor Besar (100+ karyawan)
1. Upgrade ke PostgreSQL di Render
2. Set reminder bulanan untuk backup
3. Dokumentasikan semua password di tempat aman
4. Buat SOP penggunaan

### Untuk Keamanan Extra
1. Aktifkan 2FA di GitHub & Render
2. Jangan share credentials dengan orang lain
3. Update password admin setiap 3 bulan
4. Monitor log akses di Render

### Untuk Custom Domain
1. Beli domain (GoDaddy, Cloudflare, dsb)
2. Set DNS ke Render
3. Pakai HTTPS otomatis dari Render

---

## Contact & Support

- **Render Support**: https://render.com/docs
- **Flask Docs**: https://flask.palletsprojects.com
- **Python Docs**: https://docs.python.org

---

**Selamat menggunakan Sistem Absen QR untuk kantor!** 🎯
