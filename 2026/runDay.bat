@echo off
setlocal enabledelayedexpansion

:: Check if day-parameter was passed
if "%1"=="" (
    echo Usage: runDay ^<day-number^>
    exit /b 1
)

:: Format day number with leading zero
set DAY_NUM=%1
if %DAY_NUM% LSS 10 (
    set DAY=Day0%DAY_NUM%
) else (
    set DAY=Day%DAY_NUM%
)


:: Check whether the directory exists
if not exist "%DAY%" (
    echo Error: directory "%DAY%" does not exist!
    exit /b 1
)

:: Check whether the input file exists
set INPUTFILE=in.txt
if not exist "%DAY%\%INPUTFILE%" (
    echo Error: file "%DAY%\%INPUTFILE%" does not exist!
    exit /b 1
)

if not exist "out" mkdir out

echo ****************************************
echo *           RUNNING %DAY%              *
echo ****************************************

if not exist "%DAY%\Solver.py" (
    echo Error: file "%DAY%\Solver.py" does not exist!
) else (
    set START_TIME=!time!
    python "%DAY%\Solver.py" "%DAY%\%INPUTFILE%"
    set END_TIME=!time!

    call :calculate_duration "!START_TIME!" "!END_TIME!"
    echo Duration: !DURATION!ms
    echo ========================================
    echo.
)

rmdir /s /q out
goto :eof

:calculate_duration
set START=%~1
set END=%~2

:: Remove leading zeros and spaces
set START=%START: =%
set END=%END: =%

:: Convert time to hundredths of a second
for /f "tokens=1-4 delims=:,." %%a in ("%START%") do (
    set /a "H=1%%a-100"
    set /a "M=1%%b-100"
    set /a "S=1%%c-100"
    set /a "CS=1%%d-100"
    set /a START_CS=^(^(H*60+M^)*60+S^)*100+CS
)
for /f "tokens=1-4 delims=:,." %%a in ("%END%") do (
    set /a "H=1%%a-100"
    set /a "M=1%%b-100"
    set /a "S=1%%c-100"
    set /a "CS=1%%d-100"
    set /a END_CS=^(^(H*60+M^)*60+S^)*100+CS
)

:: Calculate time difference
set /a DIFF_CS=END_CS-START_CS

:: If negative (past midnight), add 24 hours
if !DIFF_CS! lss 0 set /a DIFF_CS+=8640000

:: Convert to milliseconds
set /a DURATION=DIFF_CS*10

goto :eof

endlocal