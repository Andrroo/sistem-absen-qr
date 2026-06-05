# Panduan Akses Publik dengan ngrok

## Persyaratan
- Aplikasi Flask berjalan
- ngrok terinstall

## Instalasi

### Opsi 1: Automatic (Recommended)
1. Double-click `install_ngrok.bat`
2. Tunggu instalasi selesai

### Opsi 2: Manual
Buka PowerShell/CMD di folder `d:\Test`, jalankan:
```bash
pip install pyngrok
```

## Cara Menggunakan

1. Jalankan file `start_public.py`:
   ```bash
   python start_public.py
   ```

2. Tunggu sampai muncul output seperti:
   ```
   ✅ APLIKASI TERSEDIA DI INTERNET PUBLIK!
   ==================================================
   🌐 URL Publik: https://xxxx-xx-xxx-xxx.ngrok.io
   ==================================================
   ```

3. Copy URL publik tersebut, contoh: `https://xxxx-xx-xxx-xxx.ngrok.io`

4. **Buka URL itu di browser (PC atau HP manapun di internet)**:
   - Admin: `https://xxxx-xx-xxx-xxx.ngrok.io` (lihat QR code)
   - User: Scan QR atau buka `https://xxxx-xx-xxx-xxx.ngrok.io/attend`

5. **HP tidak perlu terhubung Wi-Fi yang sama** — cukup terhubung internet!

## Catatan Penting

- **URL berubah setiap kali restart** — catat URL yang baru
- **Jangan share URL ke orang yang tidak perlu** — siapa saja bisa akses
- **Gratis untuk development** — jika ingin URL permanen, daftar akun ngrok (gratis)
- **Jangan tutup jendela** — selama jendela terbuka, URL aktif

## Troubleshooting

**Error: `Connection refused`**
- Pastikan `python start_public.py` masih running
- Tunggu 3-5 detik sampai output URL publik muncul

**URL tidak bisa diakses**
- Pastikan Internet PC dan HP stabil
- Cek URL di browser (copy-paste dengan benar)
- Restart dengan `python start_public.py` lagi

## Opsi Alternatif (Manual)

Jika tidak ingin pakai ngrok, bisa share URL lokal:
```bash
python app.py
```
Kemudian set environment variable (di command prompt):
```bash
set PUBLIC_URL=http://192.168.1.100:5000
python app.py
```
Ganti `192.168.1.100` dengan IP PC Anda.

Tapi HP harus terhubung ke Wi-Fi yang sama.
