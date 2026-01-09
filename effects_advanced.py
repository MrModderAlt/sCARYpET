import tkinter as tk
import time
import threading
import random
import ctypes

class AdvancedEffects:
    
    @staticmethod
    def cmd_window_effect(root):
        try:
            window = tk.Toplevel(root)
            window.title("cmd.exe")
            window.geometry("800x400")
            window.configure(bg='black')
            
            text_widget = tk.Text(window, bg='black', fg='lime', font=("Courier", 10))
            text_widget.pack(fill="both", expand=True)
            text_widget.config(state="normal")
            
            commands = [
                "C:\\> SCANNING DISK...",
                "C:\\> Analyzing system files...",
                "C:\\> ERROR: Disk corruption detected",
                "C:\\> WARNING: Unauthorized access detected",
                "C:\\> VIRUS SIGNATURE: TROJAN.GENERIC",
                "C:\\> QUARANTINE FAILED",
                "C:\\> Attempting recovery...",
                "C:\\> UNRECOVERABLE_ERROR",
            ]
            
            def type_commands():
                for cmd in commands:
                    if window.winfo_exists():
                        text_widget.insert("end", cmd + "\n")
                        text_widget.see("end")
                        text_widget.update()
                        time.sleep(0.5)
                
                time.sleep(3)
                if window.winfo_exists():
                    window.destroy()
            
            threading.Thread(target=type_commands, daemon=True).start()
        except:
            pass
    
    @staticmethod
    def explorer_spam(root, count=3):
        try:
            for i in range(count):
                window = tk.Toplevel(root)
                window.title("Windows Explorer")
                window.geometry("600x400")
                
                label = tk.Label(window, 
                               text=f"ERROR: Cannot find file\nC:\\Windows\\System32\\Config\\SYSTEM",
                               font=("Arial", 12), fg='red')
                label.pack(expand=True)
                
                def close_after():
                    time.sleep(2)
                    window.destroy()
                
                threading.Thread(target=close_after, daemon=True).start()
                time.sleep(0.5)
        except:
            pass
    
    @staticmethod
    def loading_bar_effect(root, title="System Recovery", message="Repairing system files..."):
        try:
            window = tk.Toplevel(root)
            window.title(title)
            window.geometry("400x150")
            window.resizable(False, False)
            
            label = tk.Label(window, text=message, font=("Arial", 10))
            label.pack(pady=10)
            
            canvas = tk.Canvas(window, width=350, height=20, bg='white', highlightthickness=1)
            canvas.pack(pady=10)
            
            progress = 0
            
            def update_progress():
                nonlocal progress
                for _ in range(100):
                    if window.winfo_exists():
                        progress += 1
                        canvas.delete("all")
                        canvas.create_rectangle(0, 0, progress * 3.5, 20, fill='green')
                        canvas.create_text(175, 10, text=f"{progress}%", fill='black')
                        window.update()
                        time.sleep(random.uniform(0.02, 0.1))
                
                time.sleep(1)
                if window.winfo_exists():
                    window.destroy()
            
            threading.Thread(target=update_progress, daemon=True).start()
        except:
            pass
    
    @staticmethod
    def taskbar_notification(root, title="System Alert", message="Critical Error"):
        try:
            window = tk.Toplevel(root)
            window.geometry("300x100+1620+700")
            window.attributes('-topmost', True)
            window.configure(bg='lightblue')
            
            title_label = tk.Label(window, text=title, font=("Arial", 10, "bold"), bg='lightblue')
            title_label.pack(padx=10, pady=5)
            
            msg_label = tk.Label(window, text=message, font=("Arial", 9), bg='lightblue')
            msg_label.pack(padx=10)
            
            def fade_out():
                time.sleep(3)
                if window.winfo_exists():
                    window.destroy()
            
            threading.Thread(target=fade_out, daemon=True).start()
        except:
            pass
    
    @staticmethod
    def rgb_glitch(root, duration=2):
        try:
            window = tk.Toplevel(root)
            window.attributes('-fullscreen', True)
            window.attributes('-topmost', True)
            
            start_time = time.time()
            while time.time() - start_time < duration:
                r = random.randint(0, 255)
                g = random.randint(0, 255)
                b = random.randint(0, 255)
                color = f'#{r:02x}{g:02x}{b:02x}'
                
                window.configure(bg=color)
                window.update()
                time.sleep(0.05)
            
            window.destroy()
        except:
            pass
    
    @staticmethod
    def system_alert_box(root):
        try:
            window = tk.Toplevel(root)
            window.title("System Alert")
            window.geometry("400x250")
            window.resizable(False, False)
            
            frame = tk.Frame(window, bg='white')
            frame.pack(fill="both", expand=True)
            
            warning = tk.Label(frame, text="⚠", font=("Arial", 40), bg='white')
            warning.pack(pady=10)
            
            title = tk.Label(frame, text="Critical System Error", 
                            font=("Arial", 14, "bold"), bg='white')
            title.pack(pady=5)
            
            msg = tk.Label(frame, text="Your system will shut down in 5 minutes.\nSave your work immediately.",
                          font=("Arial", 10), bg='white', justify="center")
            msg.pack(pady=15)
            
            btn_frame = tk.Frame(frame, bg='white')
            btn_frame.pack()
            
            tk.Button(btn_frame, text="OK", width=10).pack(side="left", padx=5)
            tk.Button(btn_frame, text="More Info", width=10).pack(side="left", padx=5)
            
            def close_after():
                time.sleep(3)
                window.destroy()
            
            threading.Thread(target=close_after, daemon=True).start()
        except:
            pass
