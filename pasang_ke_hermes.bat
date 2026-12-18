@echo off
setlocal
cd /d "%~dp0"

echo ===================================================
echo Memulai Sinkronisasi Hermes (Skills & Memory)...
echo ===================================================

python _tools\sync_hermes.py
if %ERRORLEVEL% EQU 0 goto selesai

echo.
echo [!] Peringatan: Python tidak ditemukan di PATH.
echo Menjalankan fallback manual menggunakan xcopy...
echo.

set "HERMES_SKILLS=%LOCALAPPDATA%\hermes\skills"
if not exist "%HERMES_SKILLS%" mkdir "%HERMES_SKILLS%"
xcopy /E /I /Y "skills\catatanGithub-capture" "%HERMES_SKILLS%\catatanGithub-capture"
xcopy /E /I /Y "skills\catatanGithub-riset" "%HERMES_SKILLS%\catatanGithub-riset"
if exist "skills\github\repo-security-triage" (
    xcopy /E /I /Y "skills\github\repo-security-triage" "%HERMES_SKILLS%\github\repo-security-triage"
)

set "HERMES_MEMORIES=%LOCALAPPDATA%\hermes\memories"
if not exist "%HERMES_MEMORIES%" mkdir "%HERMES_MEMORIES%"
if not exist "%HERMES_MEMORIES%\MEMORY.md" (
    copy /Y "memory\MEMORY.md" "%HERMES_MEMORIES%\MEMORY.md"
)
if not exist "%HERMES_MEMORIES%\USER.md" (
    copy /Y "memory\USER.md" "%HERMES_MEMORIES%\USER.md"
)

echo Skills dan berkas memory dasar telah disalin.

:selesai
echo.
echo ===================================================
echo Selesai. Silakan buka aplikasi Hermes.
echo ===================================================
pause
