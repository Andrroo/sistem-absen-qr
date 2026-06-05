import threading
import time
from pyngrok import ngrok
from app import app
import os

# Konfigurasi ngrok (opsional, jika ingin set token)
# ngrok.set_auth_token("YOUR_NGROK_TOKEN")

def run_flask():
    """Jalankan Flask app di background"""
    app.run(debug=False, host="127.0.0.1", port=5000)

def start_ngrok():
    """Tunggu Flask mulai, lalu buat tunnel publik"""
    time.sleep(2)  # Tunggu Flask siap
    try:
        public_url = ngrok.connect(5000)
        print("\n" + "=" * 60)
        print("✅ APLIKASI TERSEDIA DI INTERNET PUBLIK!")
        print("=" * 60)
        print(f"🌐 URL Publik: {public_url}")
        print("=" * 60)
        print("\nScan QR dari HP tanpa harus terhubung Wi-Fi yang sama.")
        print("\nJangan tutup jendela ini. Aplikasi akan terus berjalan.")
        print("=" * 60 + "\n")
        
        # Keep ngrok running
        ngrok_process = ngrok.get_ngrok_process()
        ngrok_process.proc.wait()
    except Exception as e:
        print(f"❌ Error ngrok: {e}")

if __name__ == "__main__":
    # Jalankan Flask di thread terpisah
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    
    # Jalankan ngrok tunnel
    start_ngrok()
