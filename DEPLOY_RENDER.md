# 📋 Sistem Absen QR - Panduan Deploy ke Render

Aplikasi ini siap untuk di-deploy ke **Render** untuk production (running 24/7).

## Keuntungan Deploy ke Render

✅ Gratis dengan uptime 99%  
✅ Auto-scaling  
✅ Custom domain support  
✅ Database backup otomatis  
✅ Tidak perlu khawatir server mati  

---

## Persyaratan

1. **GitHub Account** (untuk push code)
2. **Render Account** (gratis, daftar di https://render.com)

---

## Step-by-Step Deploy

### 1. Siapkan Git Repository

```bash
cd d:\Test
git init
git add .
git commit -m "Initial commit: Sistem Absen QR"
```

Jika belum install Git, download dari: https://git-scm.com/download/win

### 2. Push ke GitHub

1. Buat repository baru di GitHub (https://github.com/new)
   - Nama: `sistem-absen-qr` (atau nama lainnya)
   - Pilih Public
   - Jangan centang "Initialize this repository"

2. Lalu push dari PC:
```bash
git remote add origin https://github.com/USERNAME/sistem-absen-qr.git
git branch -M main
git push -u origin main
```

### 3. Deploy di Render

1. Buka https://render.com dan **Sign Up**

2. Klik **Dashboard** → **New** → **Web Service**

3. Pilih **Connect a repository**
   - Authorize GitHub
   - Pilih repository `sistem-absen-qr`

4. Isi form:
   - **Name**: `sistem-absen-qr` (atau nama lainnya)
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free

5. Scroll ke bawah, klik **Create Web Service**

6. Tunggu ~2 menit deployment selesai. Anda akan dapat URL:
   ```
   https://sistem-absen-qr.onrender.com
   ```

---

## Konfigurasi Penting di Render

Setelah deploy, perlu set **Environment Variables**:

1. Di dashboard Render, pilih service Anda
2. Klik **Environment** (di bagian kiri)
3. Tambah variables:

| Variable | Value |
|----------|-------|
| `ADMIN_PASSWORD` | `password_admin_kantor_anda` |
| `PUBLIC_URL` | (kosongkan - auto) |
| `FLASK_ENV` | `production` |

Klik **Save**.

---

## Setelah Deploy

### Akses Aplikasi

- **User (Absensi)**: https://sistem-absen-qr.onrender.com/attend
- **Admin (Rekap)**: https://sistem-absen-qr.onrender.com/login
  - Password: yang Anda set di `ADMIN_PASSWORD`

### Update Password Admin

1. Di Render dashboard → **Environment**
2. Edit `ADMIN_PASSWORD`
3. Render auto-redeploy

### Backup Data

Data absensi disimpan di SQLite database (`attendance.db`). Untuk production, disarankan upgrade ke PostgreSQL (gratis di Render):

1. Render Dashboard → **Database** → **New PostgreSQL**
2. Render akan otomatis provide connection string
3. Update app.py untuk pakai PostgreSQL

---

## Troubleshooting

**"Failed to deploy"**
- Cek error log di Render dashboard
- Pastikan `requirements.txt` dan `Procfile` ada
- Cek `runtime.txt` versi Python sesuai

**"Application keeps crashing"**
- Lihat log real-time di Render dashboard
- Cek environment variables
- Pastikan `gunicorn` terpasang

**"Port not available"**
- Render otomatis assign port, tidak perlu khawatir

---

## Update Aplikasi

Setiap kali ada update di GitHub, Render otomatis re-deploy:

```bash
# Di PC Anda
git add .
git commit -m "Update fitur absensi"
git push origin main

# Render otomatis deploy dalam 2-5 menit
```

---

## Custom Domain (Opsional)

Jika ingin pakai domain sendiri (misal: `absensi.namakantor.com`):

1. Beli domain di GoDaddy, Cloudflare, atau penyedia lainnya
2. Di Render → **Settings** → **Custom Domain**
3. Ikuti instruksi DNS

---

## Support

- Render Support: https://render.com/docs
- Flask Docs: https://flask.palletsprojects.com/
- Jika ada error, screenshot dan share di Render dashboard logs

---

**Selamat! Aplikasi absensi Anda sekarang running 24/7 di cloud!** ☁️
