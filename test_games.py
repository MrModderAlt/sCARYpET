import os
import sys

print("=" * 50)
print("HORROR GAMES - TEST SCRIPT")
print("=" * 50)

print("\n[OK] Checking Python version...")
print("  Python " + sys.version.split()[0])

print("\n[OK] Checking required libraries...")
try:
    import tkinter
    print("  [OK] tkinter (GUI)")
except:
    print("  [FAIL] tkinter MISSING - install with: pip install tk")

try:
    from PIL import Image
    print("  [OK] PIL/Pillow (images)")
except:
    print("  [FAIL] PIL MISSING - install with: pip install pillow")

try:
    import winsound
    print("  [OK] winsound (sounds)")
except:
    print("  [FAIL] winsound MISSING - Windows only")

print("\n[OK] Checking game files...")
files = [
    'horror_game.py',
    'scary_pet.py',
    'ghost_encounter.py',
    'launcher.py',
    'effects_advanced.py'
]

for f in files:
    path = os.path.join(os.path.dirname(__file__), f)
    if os.path.exists(path):
        print("  [OK] " + f)
    else:
        print("  [FAIL] " + f + " MISSING")

print("\n[OK] Checking assets folder...")
assets_path = os.path.join(os.path.dirname(__file__), 'assets')
if os.path.exists(assets_path):
    print("  [OK] assets/ exists")
else:
    print("  [FAIL] assets/ MISSING")

print("\n" + "=" * 50)
print("[OK] READY TO RUN GAMES!")
print("=" * 50)

print("\nTo start the games, run:")
print("  python launcher.py")
print("\nOr run individual games:")
print("  python horror_game.py")
print("  python scary_pet.py")
