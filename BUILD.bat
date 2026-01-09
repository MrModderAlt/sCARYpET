@echo off
setlocal enabledelayedexpansion

echo ================================
echo  HORROR GAME BUILD SCRIPT
echo ================================
echo.

echo Installing dependencies...
pip install pillow pyinstaller

echo.
echo Building HorrorGame.exe...
pyinstaller --onefile --windowed --name=HorrorGame --add-data "assets;assets" --hidden-import=PIL horror_game.py

echo.
echo Building ScaryPet.exe...
pyinstaller --onefile --windowed --name=ScaryPet scary_pet.py

echo.
echo Building GhostEncounter.exe...
pyinstaller --onefile --windowed --name=GhostEncounter ghost_encounter.py

echo.
echo Building launcher.exe...
pyinstaller --onefile --windowed --name=launcher launcher.py

echo.
echo ================================
echo  BUILD COMPLETE!
echo ================================
echo.
echo Executables created in: dist\ folder
echo - dist\HorrorGame.exe (fake virus game)
echo - dist\ScaryPet.exe (innocent pet that gets scary)
echo - dist\GhostEncounter.exe (post-restart ghost)
echo - dist\launcher.exe
echo.
echo NOTE: Keep ghost_encounter.py in same folder as ScaryPet.exe
echo.
pause
