@echo off
REM Run once. Makes Windows pull NBA tracking stats every day at 10:30 AM (this laptop's clock) while you're signed in.
cd /d "%~dp0"
schtasks /create /f /tn "Prop-Lab NBA stats" /sc daily /st 10:30 /tr "\"%~dp0update_nba_context_auto.bat\""
if errorlevel 1 (echo. & echo SETUP FAILED - send Claude a screenshot. & pause & exit /b 1)
powershell -NoProfile -Command "$t=Get-ScheduledTask -TaskName 'Prop-Lab NBA stats'; $t.Settings.StartWhenAvailable=$true; $t.Settings.DisallowStartIfOnBatteries=$false; $t.Settings.StopIfGoingOnBatteries=$false; Set-ScheduledTask -InputObject $t | Out-Null"
schtasks /run /tn "Prop-Lab NBA stats"
echo.
echo Done. The first pull is running now and takes about 5 to 8 minutes. It repeats every day.
echo To stop it later: schtasks /delete /tn "Prop-Lab NBA stats"
pause
