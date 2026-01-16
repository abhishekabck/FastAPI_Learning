@echo off

echo Storing current directory in a variable
set "original_dir=%cd%"

echo Changing directory to Virtual Environment Path
cd /d "C:\Users\abhis\PycharmProjects\FastAPIProject\.venv\Scripts"

echo Activating Virtual Environment
call activate

echo setting up path again
cd /d "%original_dir%"
