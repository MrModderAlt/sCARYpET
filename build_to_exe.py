import subprocess
import sys
import os

def build_exe():
    print("Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pillow", "pyinstaller"], check=False)
    
    print("\nBuilding executable...")
    
    build_cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=HorrorGame",
        "--add-data=assets;assets",
        "--hidden-import=PIL",
        "horror_game.py"
    ]
    
    subprocess.run(build_cmd, check=False)
    
    print("\n" + "="*60)
    print("BUILD COMPLETE!")
    print("="*60)
    print("\nExecutable location: dist/HorrorGame.exe")
    print("Also created: launcher.exe (optional)")
    
    if os.path.exists("dist/HorrorGame.exe"):
        print("\n✓ HorrorGame.exe created successfully!")
    
    print("\nBuilding launcher.exe...")
    launcher_cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=launcher",
        "launcher.py"
    ]
    subprocess.run(launcher_cmd, check=False)

if __name__ == "__main__":
    build_exe()
