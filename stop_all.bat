@echo off
rem Stop by port: Frontend(9000)/Scheduler(8091)/WebSocket(8090)/Backend-Web(8089)

setlocal enabledelayedexpansion

call :stop_port 9000 Frontend
call :stop_port 8091 Scheduler
call :stop_port 8090 WebSocket
call :stop_port 8089 Backend-Web

echo All services stopped.
exit /b

:stop_port
set "PORT=%~1"
set "NAME=%~2"
set "FOUND="
rem Only match TCP rows in LISTENING state on the target port; skip PID 0.
for /f "tokens=5" %%a in ('netstat -ano ^| findstr "LISTENING" ^| findstr /c:":%PORT% "') do (
    if not "%%a"=="0" if not "%%a"=="" (
        set "FOUND=1"
        taskkill /F /T /PID %%a >nul 2>&1
    )
)
if defined FOUND (
    echo Stopped %NAME% on port %PORT%
) else (
    echo %NAME% on port %PORT% not running.
)
exit /b
