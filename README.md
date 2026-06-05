# Sistem Absen QR

Aplikasi sederhana untuk sistem absen berbasis QR dengan rekap attendance ke database SQLite.

## Fitur
- Buat sesi absen baru
- Tampilkan QR code sesi absen
- Scanner QR untuk membuka halaman absensi
- Simpan daftar hadir ke database `attendance.db`
- Lihat rekap hadir per sesi

## Menjalankan aplikasi
1. Pasang dependensi:
   ```bash
   pip install -r requirements.txt
   ```
2. Jalankan aplikasi:
   ```bash
   python app.py
   ```
3. Buka di browser dari PC:
   ```
   http://127.0.0.1:5000
   ```

## Catatan
- Jika memindai QR dari HP, pastikan HP dan PC berada di jaringan Wi-Fi yang sama.
- Akses dari HP harus menggunakan IP lokal PC, misal `http://192.168.1.100:5000`, bukan `localhost`.
- Jika ingin pakai URL khusus, set environment variable `APP_URL` sebelum menjalankan, misal:
  ```bash
  set APP_URL=http://192.168.1.100:5000
  python app.py
  ```
- Aplikasi menggunakan SQLite untuk menyimpan sesi dan daftar hadir.
- QR code berisi URL absensi sesi, misal `http://localhost:5000/attend/<session_id>`.
- Untuk memindai QR, Anda dapat menggunakan halaman scan di aplikasi atau aplikasi pemindai QR di ponsel.
