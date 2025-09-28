@echo off
:: Prompt for commit message
set /p msg=Enter commit message: 

:: Stage all file changes (Create, Update, Delete)
git add -A

:: Commit with message
git commit -m "%msg%"

:: Push to origin main
git push origin main
