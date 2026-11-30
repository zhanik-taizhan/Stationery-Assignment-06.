@echo off
cd /d "%~dp0"
if not exist ".runtime" mkdir ".runtime"
if not exist ".runtime\flows.json" copy /y "LowCode\flows.json" ".runtime\flows.json" >nul
npx --yes node-red --settings "%CD%\LowCode\settings.js" --userDir "%CD%\.runtime"
