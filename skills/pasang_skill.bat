@echo off
set "HERMES_SKILLS=%LOCALAPPDATA%\hermes\skills"
if not exist "%HERMES_SKILLS%" mkdir "%HERMES_SKILLS%"
xcopy /E /I /Y "%~dp0catatanGithub-capture" "%HERMES_SKILLS%\catatanGithub-capture"
xcopy /E /I /Y "%~dp0catatanGithub-riset" "%HERMES_SKILLS%\catatanGithub-riset"
if exist "%~dp0github\repo-security-triage" (
    xcopy /E /I /Y "%~dp0github\repo-security-triage" "%HERMES_SKILLS%\github\repo-security-triage"
)
echo.
echo ===================================================
echo Skill catatanGithub berhasil disalin ke Hermes!
echo Lokasi: %HERMES_SKILLS%
echo ===================================================
pause
