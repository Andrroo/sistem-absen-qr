#!/usr/bin/env python
"""
Script untuk mengubah password admin dengan mudah
"""

import os
from dotenv import load_dotenv, set_key

# Load .env file
env_file = ".env"
if not os.path.exists(env_file):
    print("❌ File .env tidak ditemukan!")
    print("   Salin dari .env.example: copy .env.example .env")
    exit(1)

load_dotenv(env_file)

print("\n" + "="*60)
print("🔐 UBAH PASSWORD ADMIN")
print("="*60)

current_password = os.getenv("ADMIN_PASSWORD", "admin123")
print(f"\nPassword saat ini: {current_password}")

# Input password baru
print("\nPassword baru harus:")
print("  • Minimal 8 karakter")
print("  • Kombinasi huruf + angka (recommended: tambah simbol)")

new_password = input("\nMasukkan password baru: ").strip()

if not new_password:
    print("❌ Password tidak boleh kosong!")
    exit(1)

if len(new_password) < 8:
    print("❌ Password minimal 8 karakter!")
    exit(1)

# Confirm password
confirm_password = input("Konfirmasi password: ").strip()

if new_password != confirm_password:
    print("❌ Password tidak sama!")
    exit(1)

# Update .env file
try:
    set_key(env_file, "ADMIN_PASSWORD", new_password)
    print("\n✅ Password berhasil diubah!")
    print(f"   Password baru: {new_password}")
    print("\n⚠️  PENTING:")
    print("   1. Restart aplikasi Flask untuk perubahan berlaku")
    print("   2. Gunakan password baru untuk login admin")
    print("   3. JANGAN share password dengan orang lain")
    print("\n" + "="*60)
except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)
