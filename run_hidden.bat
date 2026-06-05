@echo off
REM Jalankan Flask app di latar belakang tanpa menampilkan jendela terminal
start "" pythonw app.py
echo Aplikasi absensi telah dimulai di background.
echo Buka browser dan akses: http://127.0.0.1:5000
pause
