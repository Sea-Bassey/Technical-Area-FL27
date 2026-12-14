@echo off
rem Takes Technical Area out again. Settings and career data stay; add -Purge to delete them too.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" -Remove %*
pause
