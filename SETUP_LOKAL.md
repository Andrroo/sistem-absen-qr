# Setup Lokal untuk Testing Sebelum Deploy

## 1. Siapkan Environment

```bash
# Buka PowerShell/CMD di folder d:\Test

# Install dependencies
pip install -r requirements.txt

# Test jalankan lokal
python app.py
```

## 2. Cek Aplikasi

- Buka browser: http://127.0.0.1:5000/attend
- User dapat input nama
- Admin login: http://127.0.0.1:5000/login
  - Password default: `admin123`
  - Bisa ubah di environment variable sebelum jalankan

## 3. Test Login Admin

```bash
# Di PowerShell, set password
set ADMIN_PASSWORD=password_baru

# Jalankan
python app.py
```

## 4. Verifikasi Fitur

### User Features:
- [ ] Input nama di form
- [ ] QR code terlihat
- [ ] Absensi terekam

### Admin Features:
- [ ] Login dengan password
- [ ] Lihat rekap absensi
- [ ] Filter per bulan
- [ ] Export CSV
- [ ] Export Excel

## 5. Siap Deploy

Jika semua berfungsi, lanjut ke:
- Buka `DEPLOY_RENDER.md` untuk instruksi deploy ke cloud

---

## Catatan Penting untuk Kantor

- **Password Admin**: Ganti `admin123` dengan password yang aman
- **Backup Database**: Download `attendance.db` secara berkala
- **Maintenance**: Cek aplikasi minimal seminggu sekali
- **Update Data**: Password bisa diganti kapan saja

**Setup berhasil!** 🎉
