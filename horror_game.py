import tkinter as tk
from tkinter import messagebox
import ctypes
import threading
import time
import random
import os
import sys
from PIL import Image, ImageDraw, ImageFont
import winsound
import subprocess

class HorrorGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.running = True
        self.root.protocol("WM_DELETE_WINDOW", self.close_game)
        self.popup_windows = []
        self.asset_path = self.get_asset_path()
        
    def get_asset_path(self):
        if getattr(sys, 'frozen', False):
            base_path = sys._MEIPASS
        else:
            base_path = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_path, 'assets')
    
    def set_wallpaper(self, image_path):
        try:
            ctypes.windll.user32.SystemParametersInfoW(20, 0, image_path, 3)
        except Exception as e:
            pass
    
    def create_horror_image(self, text_override=None):
        try:
            width, height = 1920, 1080
            img = Image.new('RGB', (width, height), color='black')
            draw = ImageDraw.Draw(img)
            
            lines = [
                "CRITICAL SYSTEM ERROR",
                "ERROR CODE: 0x80004005",
                "INFECTED_SYSTEM_DETECTED",
                "",
                "SCAN NOW OR LOSE ALL DATA",
            ]
            
            if text_override:
                lines = [text_override]
            
            y = height // 2 - 150
            for line in lines:
                draw.text((50, y), line, fill='red')
                y += 80
            
            wallpaper_path = os.path.join(os.path.expanduser('~'), 'horror_wallpaper.bmp')
            img.save(wallpaper_path)
            return wallpaper_path
        except Exception as e:
            return None
    
    def show_fake_error(self, title, message):
        try:
            messagebox.showerror(title, message)
        except:
            pass
    
    def show_fake_warning(self, title, message):
        try:
            messagebox.showwarning(title, message)
        except:
            pass
    
    def flash_screen(self, duration=1, flashes=5, color='red'):
        try:
            flash_window = tk.Toplevel(self.root)
            flash_window.attributes('-fullscreen', True)
            flash_window.attributes('-topmost', True)
            flash_window.configure(bg='red')
            
            def flash():
                try:
                    for i in range(flashes * 2):
                        c = color if i % 2 == 0 else 'black'
                        flash_window.configure(bg=c)
                        flash_window.update()
                        time.sleep(duration / (flashes * 2))
                    flash_window.destroy()
                except:
                    pass
            
            threading.Thread(target=flash, daemon=True).start()
        except:
            pass
    
    def play_error_sound(self):
        try:
            frequencies = [
                (1000, 100), (500, 100), (800, 150),
                (300, 200), (700, 100), (1200, 150)
            ]
            for freq, dur in frequencies:
                if self.running:
                    winsound.Beep(freq, dur)
                    time.sleep(0.1)
        except:
            pass
    
    def corruption_effect(self):
        try:
            window = tk.Toplevel(self.root)
            window.attributes('-fullscreen', True)
            window.attributes('-topmost', True)
            window.configure(bg='black')
            
            label = tk.Label(window, text="", font=("Courier", 24), fg='lime', bg='black')
            label.pack(expand=True)
            
            corrupted_text = [
                "CORRUPTING FILES...",
                "F1L3S_D4M4G3D.SYS",
                "BOOT_SECTOR_ERROR",
                "REGISTRY_FAILURE",
                "DISK_READ_ERROR",
                "MEMORY_ALLOCATION_FAILED",
                "KERNEL_PANIC",
                "RANSOMWARE_DETECTED.EXE",
                "!@#$%^&*()*&^%$#@!",
                "VIRUS.EXE EXECUTING",
                "ACCESS_DENIED",
                "SYSTEM COMPROMISED",
                "YOUR FILES ARE LOCKED"
            ]
            
            def corrupt():
                try:
                    for _ in range(30):
                        if self.running:
                            label.config(text=random.choice(corrupted_text))
                            label.update()
                            time.sleep(0.15)
                    window.destroy()
                except:
                    pass
            
            threading.Thread(target=corrupt, daemon=True).start()
        except:
            pass
    
    def glitch_effect(self):
        try:
            window = tk.Toplevel(self.root)
            window.attributes('-fullscreen', True)
            window.attributes('-topmost', True)
            
            colors = ['red', 'black', 'green', 'blue', 'white', 'yellow']
            
            for _ in range(50):
                if self.running:
                    window.configure(bg=random.choice(colors))
                    window.update()
                    time.sleep(0.05)
            
            window.destroy()
        except:
            pass
    
    def cascade_errors(self):
        errors = [
            ("CRITICAL_ERROR_0x00000001", "SYSTEM_FAULT_IN_NONPAGED_AREA\nThe system has encountered a fatal exception."),
            ("DISK_ERROR", "BAD_SECTOR_DETECTED at address 0x8FA0280\nDisk corruption spreading rapidly..."),
            ("VIRUS_ALERT", "RANSOMWARE.CRYPTOLOCKER DETECTED\nEncryption process started. Cannot be stopped."),
            ("MEMORY_ERROR", "FATAL_EXCEPTION_ERROR\nPhysical memory corruption detected."),
            ("DRIVER_FAILURE", "DRIVER_IRQL_NOT_LESS_OR_EQUAL\nDevice driver initialization failed."),
            ("REGISTRY_CORRUPTION", "REGISTRY_HIVE_ERROR\nCritical registry files corrupted beyond recovery."),
            ("BOOT_ERROR", "BOOTMGR_MISSING\nBoot device not found. System cannot recover."),
            ("NETWORK_ERROR", "WORM_SPREADING.SYS\nNetwork activity detected. Possible data exfiltration."),
        ]
        
        for title, message in errors:
            if self.running:
                self.play_error_sound()
                self.show_fake_error(title, message)
                time.sleep(1.5)
    
    def spam_popups(self, count=5):
        def create_popup(i):
            try:
                messages = [
                    "Your system is INFECTED!",
                    "DATA LOSS IMMINENT!",
                    "RANSOMWARE DETECTED!",
                    "CLICK HERE TO FIX!",
                    "SYSTEM FAILURE IN 60 SECONDS!",
                ]
                self.show_fake_error("VIRUS_ALERT.EXE", random.choice(messages))
            except:
                pass
        
        for i in range(count):
            if self.running:
                threading.Thread(target=create_popup, args=(i,), daemon=True).start()
                time.sleep(0.3)
    
    def change_wallpaper_random(self):
        texts = [
            "YOUR FILES ARE ENCRYPTED",
            "PAY 500 BTC OR LOSE EVERYTHING",
            "SYSTEM WILL SHUTDOWN IN 10 SECONDS",
            "INFECTED WITH MALWARE",
            "BACKDOOR.TROJAN INSTALLED",
        ]
        path = self.create_horror_image(random.choice(texts))
        if path:
            self.set_wallpaper(path)
    
    def mouse_move_effect(self):
        try:
            def move_mouse():
                for _ in range(20):
                    if self.running:
                        x = random.randint(100, 1800)
                        y = random.randint(100, 1000)
                        ctypes.windll.user32.SetCursorPos(x, y)
                        time.sleep(0.1)
            
            threading.Thread(target=move_mouse, daemon=True).start()
        except:
            pass
    
    def bsod_effect(self):
        try:
            window = tk.Toplevel(self.root)
            window.attributes('-fullscreen', True)
            window.attributes('-topmost', True)
            window.configure(bg='#0000AA')
            
            frame = tk.Frame(window, bg='#0000AA')
            frame.pack(expand=True)
            
            title = tk.Label(frame, text="A FATAL EXCEPTION 0E HAS OCCURRED AT 0028:C0012345",
                            font=("Courier", 14), bg='#0000AA', fg='white')
            title.pack(pady=20)
            
            error_text = tk.Label(frame, text="""
EXCEPTION: ACCESS VIOLATION (0xC0000005)
ADDRESS: 0x80003AB7
SYSTEM HALTED
UNABLE TO CONTINUE

YOU WILL LOSE ANY UNSAVED INFORMATION

Press any key to continue or shut down the computer.
""", font=("Courier", 12), bg='#0000AA', fg='white', justify='left')
            error_text.pack(padx=20, pady=20)
            
            def close_bsod():
                time.sleep(4)
                window.destroy()
            
            threading.Thread(target=close_bsod, daemon=True).start()
            
            self.play_error_sound()
        except:
            pass
    
    def run_game_sequence(self):
        sequences = [
            lambda: (self.show_fake_warning("System Scan", "Scanning system for threats...\nDO NOT CLOSE THIS WINDOW"), time.sleep(2)),
            self.corruption_effect,
            lambda: time.sleep(1),
            self.bsod_effect,
            lambda: time.sleep(2),
            self.glitch_effect,
            lambda: self.change_wallpaper_random(),
            lambda: time.sleep(1),
            lambda: self.cascade_errors(),
            lambda: self.flash_screen(duration=2, flashes=8),
            self.corruption_effect,
            lambda: self.spam_popups(3),
            lambda: self.mouse_move_effect(),
            self.glitch_effect,
            lambda: self.change_wallpaper_random(),
            lambda: self.flash_screen(duration=1, flashes=5, color='green'),
            self.corruption_effect,
            lambda: self.spam_popups(4),
            self.bsod_effect,
        ]
        
        for sequence in sequences:
            if self.running:
                try:
                    sequence()
                except:
                    pass
                time.sleep(1)
    
    def start(self):
        self.show_fake_warning("System Security Scan", "Critical system scan initiated.\nPlease wait while we check your computer.\n\nYou cannot close this window.")
        
        wallpaper_path = self.create_horror_image()
        if wallpaper_path:
            self.set_wallpaper(wallpaper_path)
        
        self.root.after(1000, self.run_game_sequence)
        
        try:
            self.root.mainloop()
        except:
            pass
    
    def close_game(self):
        self.running = False
        try:
            for window in self.popup_windows:
                try:
                    window.destroy()
                except:
                    pass
            self.root.destroy()
        except:
            pass
        finally:
            sys.exit(0)

if __name__ == "__main__":
    game = HorrorGame()
    game.start()
