@echo off
REM Silent daily pull of this season's NBA tracking stats. Set up once by engine\setup_auto.bat. Log: engine\out\update_nba_context.log
cd /d "%~dp0\.."
if not exist engine\out mkdir engine\out
set LOG=engine\out\update_nba_context.log
set PY=python
py -3.14 --version >nul 2>nul && set PY=py -3.14
git pull --rebase --autostash > %LOG% 2>&1
%PY% engine\nba\fetch_context.py 2026-27 >> %LOG% 2>&1
if errorlevel 1 exit /b 1
git add -f engine/data/context/2026-27
git commit -m "laptop: NBA matchup context" >> %LOG% 2>&1
git pull --rebase --autostash >> %LOG% 2>&1
git push >> %LOG% 2>&1
