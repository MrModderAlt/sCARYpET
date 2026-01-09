@echo off
echo Building Horror Game EXE...
echo.

pip install -r requirements.txt

pyinstaller --onefile --windowed --icon=icon.ico --add-data "icon.ico;." horror_game.py

echo.
echo Build complete! The EXE is in the 'dist' folder
echo.
pause
