@echo off
REM Jalankan Flask dengan URL publik manual
REM Ganti IP_PC dengan IP lokal PC Anda (contoh: 192.168.1.100)
REM Atau pakai localhost jika cuma untuk PC sendiri

setlocal enabledelayedexpansion
if "%1"=="" (
    echo.
    echo PANDUAN: Jalankan dengan IP lokal PC Anda
    echo.
    echo Contoh:
    echo   start_local_public.bat 192.168.1.100
    echo.
    echo Atau lihat IP PC dengan command:
    echo   ipconfig
    echo.
    set /p IP="Masukkan IP PC Anda: "
) else (
    set IP=%1
)

echo.
echo Aplikasi akan berjalan di: http://!IP!:5000
echo.

set PUBLIC_URL=http://!IP!:5000
python app.py

pause
