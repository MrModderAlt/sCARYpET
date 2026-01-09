@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo Building Horror Game EXE...
echo Creating onefile executable...
pyinstaller --onefile --windowed horror_game.py

echo.
echo Build complete! The EXE is in the 'dist' folder
echo Executable: dist\horror_game.exe
echo.
pause
