@echo off
rem Start the pack server in the background and open the play page.
cd /d "%~dp0"
netstat -ano | findstr ":8765 " | findstr LISTENING >nul && (echo already running at http://127.0.0.1:8765/site/play.html & goto open)
start "strudel-pack server" /min .venv\Scripts\python.exe -m packer serve
ping -n 2 127.0.0.1 >nul
echo started: http://127.0.0.1:8765/site/play.html  (stop.cmd to stop)
:open
start http://127.0.0.1:8765/site/play.html
