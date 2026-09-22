@echo off
rem Stop whatever is serving port 8765 (the pack server).
set found=
for /f "tokens=5" %%p in ('netstat -ano ^| findstr ":8765 " ^| findstr LISTENING') do (
  taskkill /pid %%p /f >nul 2>&1 && set found=1
)
if defined found (echo stopped) else (echo not running)
