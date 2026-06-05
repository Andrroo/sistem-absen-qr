# 🔑 Panduan Ubah Password Admin

Ada 3 cara untuk ubah password admin:

---

## Cara 1: Script Otomatis (PALING MUDAH) ⭐

Cukup double-click file ini:

```
change_password.bat
```

Atau jalankan di PowerShell/CMD:
```bash
python change_password.py
```

**Cara kerja:**
1. Script akan tanya password saat ini
2. Masukkan password baru (minimal 8 karakter)
3. Confirm password
4. Password otomatis tersimpan di `.env`
5. Restart aplikasi untuk perubahan berlaku

**Keuntungan:**
- ✅ Mudah, tidak perlu edit file manual
- ✅ Validasi otomatis
- ✅ Tidak bisa typo

---

## Cara 2: Edit File .env Manual

1. Buka file `.env` dengan text editor (Notepad, VS Code)
2. Cari baris: `ADMIN_PASSWORD=admin123`
3. Ubah jadi: `ADMIN_PASSWORD=password_baru_anda`
4. Simpan file
5. Restart aplikasi Flask

**Contoh:**
```
# Sebelum:
ADMIN_PASSWORD=admin123

# Sesudah:
ADMIN_PASSWORD=Kantor2024!Absen@
```

⚠️ **Hati-hati:**
- Jangan ada spasi di kiri/kanan password
- Password case-sensitive (besar-kecil huruf berbeda)
- Jangan gunakan karakter `=` di password

---

## Cara 3: Environment Variable (Production - Render)

Untuk production di Render:

1. Buka Render dashboard
2. Pilih service Anda
3. Klik **Settings** → **Environment**
4. Edit variable: `ADMIN_PASSWORD`
5. Masukkan password baru
6. Klik **Save**
7. Render otomatis re-deploy dalam 1-2 menit

**URL setelah deploy:**
- Login: `https://sistem-absen-qr.onrender.com/login`
- Password baru akan berlaku setelah re-deploy

---

## Password Best Practices

✅ **Gunakan password yang kuat:**
- Minimal 8-12 karakter
- Kombinasi: HURUF + angka + Simbol
- Contoh: `Kantor2024!Absen@`

❌ **JANGAN gunakan:**
- Password mudah (123456, password, qwerty)
- Password yang sama dengan user lain
- Password yang berisi nama/tanggal lahir

---

## Cara Cek Password Sudah Berubah

1. Restart aplikasi: `python app.py`
2. Buka: `http://127.0.0.1:5000/login`
3. Coba login dengan password baru
4. Jika berhasil → password sudah berubah ✅

---

## Troubleshooting

**Q: Password lama masih bisa login?**
A: Restart Flask app dulu (`python app.py`), jangan hanya refresh browser

**Q: Lupa password baru?**
A: Edit `.env` file kembali atau jalankan `change_password.py`

**Q: Script error?**
A: Pastikan `python-dotenv` sudah installed: `pip install python-dotenv`

**Q: File .env tidak ada?**
A: Copy dari `.env.example`: `copy .env.example .env`

---

## Struktur File

```
d:\Test\
├── app.py                 ← Aplikasi utama
├── .env                   ← Password & config (JANGAN commit)
├── .env.example           ← Template (contoh)
├── change_password.py     ← Script ubah password
├── change_password.bat    ← Shortcut Windows
└── ...
```

---

## Checklist

- [ ] Password sudah diubah dari `admin123`
- [ ] Aplikasi sudah di-restart
- [ ] Coba login dengan password baru
- [ ] Password tersimpan di `.env`
- [ ] `.env` tidak di-commit ke GitHub

---

**Selamat! Password admin sudah diubah dengan aman!** 🔐
