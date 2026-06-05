# ✅ Quick Start - Sistem Absen QR untuk Kantor

## Apa Itu Sistem Ini?

Aplikasi web untuk absensi kantor berbasis QR code dengan fitur:
- ✅ User scan QR → input nama → absensi tercatat
- ✅ Admin dashboard → lihat rekap → export CSV/Excel
- ✅ Running 24/7 di cloud (Render)
- ✅ Data tersimpan di database
- ✅ Filter rekap per bulan

---

## Alur Singkat

```
1. Admin buka dashboard
   ↓
2. Admin tampilkan QR code ke karyawan
   ↓
3. Karyawan scan QR (atau buka link di HP)
   ↓
4. Karyawan isi nama → kirim
   ↓
5. Absensi terekam di database
   ↓
6. Admin bisa lihat rekap & export data
```

---

## Setup - 3 Tahap

### Tahap 1: Test Lokal (5 menit)
```bash
cd d:\Test
pip install -r requirements.txt
python app.py
```
- Buka: http://127.0.0.1:5000/attend
- Cek QR code, form input, absensi

Lihat: `SETUP_LOKAL.md`

### Tahap 2: Push ke GitHub (10 menit)
```bash
git init
git add .
git commit -m "Initial: Sistem Absen QR"
git remote add origin https://github.com/USERNAME/sistem-absen-qr.git
git push -u origin main
```

Lihat: `DEPLOY_RENDER.md` (bagian "Push ke GitHub")

### Tahap 3: Deploy ke Render (10 menit)
1. Sign up di https://render.com
2. Connect GitHub repository
3. Set environment variables
4. Deploy

Lihat: `DEPLOY_RENDER.md` (bagian "Deploy di Render")

**Total waktu: ~30 menit** ⏱️

---

## File-File Penting

| File | Tujuan |
|------|--------|
| `app.py` | Backend utama (Flask) |
| `requirements.txt` | Daftar dependencies |
| `Procfile` | Config untuk Render |
| `runtime.txt` | Python version |
| `templates/` | HTML frontend |
| `DEPLOY_RENDER.md` | Panduan deploy ke cloud |
| `SETUP_LOKAL.md` | Panduan test lokal |
| `SECURITY_MAINTENANCE.md` | Keamanan & maintenance |

---

## Default Credentials

```
Admin URL: /login
Admin Password: admin123

User URL: /attend
(Tidak perlu password)
```

**Ubah password admin sebelum production!**

---

## Setelah Deploy - Checklist

- [ ] Cek URL di Render: `https://sistem-absen-qr.onrender.com`
- [ ] Buka `/attend` → test input absensi
- [ ] Buka `/login` → login dengan password
- [ ] Set custom `ADMIN_PASSWORD` di Render
- [ ] Download `attendance.db` untuk backup
- [ ] Share link `/attend` ke karyawan

---

## URL Production (Contoh)

```
Admin Login:  https://sistem-absen-qr.onrender.com/login
User Absensi: https://sistem-absen-qr.onrender.com/attend

QR Code di admin dashboard otomatis point ke:
https://sistem-absen-qr.onrender.com/attend
```

---

## FAQ

**Q: Bagaimana jika laptop ditutup?**
A: Tidak masalah, aplikasi tetap jalan di Render cloud (24/7)

**Q: Berapa biaya?**
A: Gratis dengan Render free tier (uptime 99%)

**Q: Bisa pakai domain sendiri?**
A: Ya, upgrade ke Render Pro dan set custom domain

**Q: Bagaimana backup data?**
A: Export dari admin dashboard atau download `attendance.db`

**Q: Bisa pakai database lain?**
A: Ya, upgrade ke PostgreSQL di Render (gratis)

**Q: Password admin bisa diganti?**
A: Ya, set `ADMIN_PASSWORD` di Render environment variables

---

## Dokumentasi Lengkap

- `SETUP_LOKAL.md` → Test & setup lokal
- `DEPLOY_RENDER.md` → Deploy ke cloud step-by-step
- `SECURITY_MAINTENANCE.md` → Keamanan & perawatan
- `README.md` → Info teknis project

---

## Support & Troubleshooting

❌ **Error?** Lihat `DEPLOY_RENDER.md` bagian Troubleshooting

❌ **Security concern?** Lihat `SECURITY_MAINTENANCE.md`

❌ **Setup lokal error?** Lihat `SETUP_LOKAL.md`

---

## Next Steps

1. ✅ Test lokal dengan `python app.py`
2. ✅ Create GitHub repository
3. ✅ Push code ke GitHub
4. ✅ Deploy ke Render
5. ✅ Ubah admin password
6. ✅ Share `/attend` link ke karyawan
7. ✅ Monitor & backup data bulanan

---

**Selamat! Sistem absensi kantor Anda siap beroperasi!** 🚀
