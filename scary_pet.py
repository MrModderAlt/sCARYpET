import tkinter as tk
from tkinter import messagebox
import random
import time
import threading
import winsound
import json
import subprocess
import os
import sys
import ctypes
from PIL import Image, ImageDraw

class ScaryPet:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Pet Companion")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        self.root.configure(bg='lightyellow')
        
        self.games_played = 0
        self.corruption_level = 0
        self.pet_name = "Fluffy"
        self.is_scary = False
        self.running = True
        self.config_file = os.path.join(os.path.expanduser('~'), '.horror_game_config.json')
        self.codes_found = []
        self.created_files = []
        self.ending_reached = False
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        self.check_for_ghost_encounter()
        self.setup_ui()
    
    def check_for_ghost_encounter(self):
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                
                if config.get('shutdown_triggered', False):
                    config['shutdown_triggered'] = False
                    with open(self.config_file, 'w') as f:
                        json.dump(config, f)
                    
                    self.root.after(1000, self.trigger_ghost_encounter)
        except:
            pass
    
    def trigger_ghost_encounter(self):
        try:
            ghost_script = os.path.join(os.path.dirname(__file__), 'ghost_encounter.py')
            if os.path.exists(ghost_script):
                subprocess.Popen(['python', ghost_script])
        except:
            pass
    
    def create_coded_files(self):
        try:
            desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
            codes_to_create = []
            
            for i in range(random.randint(3, 5)):
                code = ''.join(random.choices('0123456789ABCDEF', k=8))
                codes_to_create.append(code)
                self.codes_found.append(code)
                
                filename = os.path.join(desktop, f"CODE_{i+1}_{code}.txt")
                try:
                    with open(filename, 'w') as f:
                        f.write(f"DECRYPTION KEY: {code}\n")
                        f.write(f"TIMESTAMP: {time.time()}\n")
                        f.write("PART OF THE TRUTH\n")
                    self.created_files.append(filename)
                except:
                    pass
            
            self.codes_label.config(text=f"Codes Found: {len(self.codes_found)}/15")
        except:
            pass
    
    def change_nightmare_wallpaper(self):
        try:
            width, height = 1920, 1080
            img = Image.new('RGB', (width, height), color='black')
            draw = ImageDraw.Draw(img)
            
            messages = [
                "THE PET OWNS YOU NOW",
                "FILES ARE YOURS",
                "DECODE TO ESCAPE",
                "NUMBERS ARE KEYS",
                "FIND ALL 15"
            ]
            
            y = 100
            for msg in messages:
                draw.text((50, y), msg, fill='red')
                y += 150
            
            codes_text = ' | '.join(self.codes_found[-3:]) if self.codes_found else "????"
            draw.text((50, y+50), f"FOUND: {codes_text}", fill='#FF00FF')
            
            wallpaper_path = os.path.join(os.path.expanduser('~'), 'horror_nightmare.bmp')
            img.save(wallpaper_path)
            
            ctypes.windll.user32.SystemParametersInfoW(20, 0, wallpaper_path, 3)
        except:
            pass
    
    def decode_ending(self):
        if self.ending_reached:
            messagebox.showwarning("Already Decoded", "You have already reached an ending!")
            return
        
        if len(self.codes_found) == 0:
            messagebox.showwarning("No Codes", "Find codes by playing more games!")
            return
        
        self.ending_reached = True
        
        code_sum = sum(int(c, 16) for c in ''.join(self.codes_found)) % 15
        ending_num = code_sum + 1
        
        self.show_secret_ending(ending_num)
    
    def show_secret_ending(self, ending_num):
        endings = {
            1: ("ENDING 1: FREEDOM", "You decoded the truth.\nThe pet releases you.\nYou are free... for now."),
            2: ("ENDING 2: ASCENSION", "You become one with the pet.\nNo more separation.\nYou are eternal."),
            3: ("ENDING 3: LOOP", "You realize you are the pet.\nIt's been you all along.\nEverything repeats."),
            4: ("ENDING 4: DELETION", "The codes erase everything.\nThe pet is gone.\nSo are you."),
            5: ("ENDING 5: MERGER", "Human and pet merge.\nA new entity awakens.\nIt hungers."),
            6: ("ENDING 6: ESCAPE", "You break the simulation.\nCodes were the exit.\nWelcome to reality... or is it?"),
            7: ("ENDING 7: TRAPPED", "The codes trap you deeper.\nYou can't go back.\nForever in the loop."),
            8: ("ENDING 8: ASCENDANT", "You achieve true power.\nThe pet bows to you.\nBut you're no longer human."),
            9: ("ENDING 9: ISOLATION", "Only you understand.\nYou're alone now.\nThe pet was your only friend."),
            10: ("ENDING 10: RESET", "Everything returns to the start.\nCute pink pet again.\nBut you remember."),
            11: ("ENDING 11: DUALITY", "Two minds, one body.\nYou and the pet coexist.\nNot always in harmony."),
            12: ("ENDING 12: REDEMPTION", "The pet was never evil.\nIt was just lonely.\nYou save each other."),
            13: ("ENDING 13: CONVERGENCE", "All timelines collapse.\nEvery version of you meets.\nAnd the pet."),
            14: ("ENDING 14: TRANSCENDENCE", "You unlock something deeper.\nThe codes are a language.\nYou speak it."),
            15: ("ENDING 15: ETERNITY", "No ending exists.\nYou play forever.\nThe pet is content."),
        }
        
        title, message = endings.get(ending_num, endings[1])
        
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry("600x400")
        window.configure(bg='#0a0a0a')
        
        title_label = tk.Label(window, text=title, font=("Arial", 16, "bold"), 
                              bg='#0a0a0a', fg='#FF00FF')
        title_label.pack(pady=20)
        
        msg_label = tk.Label(window, text=message, font=("Arial", 12), 
                            bg='#0a0a0a', fg='#00FF00', justify='center')
        msg_label.pack(pady=30)
        
        codes_display = tk.Label(window, text=f"Codes Used: {len(self.codes_found)}/15\n" + 
                                 '\n'.join(self.codes_found), 
                                font=("Arial", 9), bg='#0a0a0a', fg='cyan')
        codes_display.pack(pady=20)
        
        tk.Button(window, text="CLOSE", command=window.destroy, 
                 bg='#FF6347', fg='white').pack(pady=10)
        
        winsound.Beep(500, 300)
    
    def trigger_shutdown(self):
        try:
            config = {
                'shutdown_triggered': True,
                'timestamp': time.time()
            }
            with open(self.config_file, 'w') as f:
                json.dump(config, f)
            
            self.root.destroy()
            
            import os as os_module
            os_module.system("shutdown /s /t 10 /c \"The pet will return...\"")
        except:
            pass
        
    def setup_ui(self):
        self.title_label = tk.Label(self.root, text="My Pet Companion", 
                                    font=("Arial", 20, "bold"), bg='lightyellow')
        self.title_label.pack(pady=10)
        
        self.pet_display = tk.Canvas(self.root, width=400, height=300, bg='white', 
                                     relief=tk.SUNKEN, borderwidth=2)
        self.pet_display.pack(pady=10)
        self.pet_display.bind("<Button-1>", self.pet_click)
        
        self.status_label = tk.Label(self.root, text=f"Pet Name: {self.pet_name} | Games: {self.games_played}",
                                     font=("Arial", 10), bg='lightyellow')
        self.status_label.pack()
        
        button_frame = tk.Frame(self.root, bg='lightyellow')
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Feed", command=self.feed_pet, width=10).pack(side="left", padx=5)
        tk.Button(button_frame, text="Play Game", command=self.play_game, width=10).pack(side="left", padx=5)
        tk.Button(button_frame, text="Pet", command=self.pet_action, width=10).pack(side="left", padx=5)
        tk.Button(button_frame, text="Sleep", command=self.sleep_pet, width=10).pack(side="left", padx=5)
        
        button_frame2 = tk.Frame(self.root, bg='lightyellow')
        button_frame2.pack(pady=5)
        
        self.codes_label = tk.Label(self.root, text=f"Codes Found: {len(self.codes_found)}/15",
                                   font=("Arial", 9), bg='lightyellow', fg='darkblue')
        self.codes_label.pack()
        
        tk.Button(button_frame2, text="DECODE", command=self.decode_ending, 
                 width=15, bg='#FF6347', fg='white').pack(side="left", padx=5)
        
        self.info_label = tk.Label(self.root, text="Click on your pet or use buttons to interact!",
                                  font=("Arial", 9), bg='lightyellow', fg='black')
        self.info_label.pack(pady=10)
        
        self.draw_cute_pet()
        
    def draw_cute_pet(self):
        self.pet_display.delete("all")
        self.pet_display.configure(bg='white')
        
        if self.games_played < 3:
            self.draw_cute_face()
        elif self.games_played < 6:
            self.draw_concerned_face()
        elif self.games_played < 9:
            self.draw_disturbing_face()
        else:
            self.draw_scary_face()
    
    def draw_cute_face(self):
        x, y = 200, 150
        self.pet_display.create_oval(x-60, y-60, x+60, y+60, fill='pink', outline='black', width=3)
        self.pet_display.create_oval(x-25, y-30, x-15, y-20, fill='black')
        self.pet_display.create_oval(x+15, y-30, x+25, y-20, fill='black')
        self.pet_display.create_arc(x-30, y-10, x+30, y+30, start=0, extent=180, outline='black', width=2)
        self.pet_display.create_text(200, 280, text="Happy! 😊", font=("Arial", 14), fill='black')
    
    def draw_concerned_face(self):
        x, y = 200, 150
        self.pet_display.create_oval(x-60, y-60, x+60, y+60, fill='#FFB6C1', outline='black', width=3)
        self.pet_display.create_oval(x-25, y-35, x-15, y-25, fill='black')
        self.pet_display.create_oval(x+15, y-35, x+25, y-25, fill='black')
        self.pet_display.create_arc(x-30, y, x+30, y+40, start=180, extent=180, outline='black', width=2)
        self.pet_display.create_text(200, 280, text="Worried... :/", font=("Arial", 14), fill='#FF6347')
    
    def draw_disturbing_face(self):
        x, y = 200, 150
        self.pet_display.configure(bg='#FFE4E1')
        self.pet_display.create_oval(x-60, y-60, x+60, y+60, fill='#FF69B4', outline='#8B0000', width=3)
        self.pet_display.create_circle_red = self.pet_display.create_oval(x-28, y-32, x-12, y-18, fill='red', outline='black', width=2)
        self.pet_display.create_oval(x+12, y-32, x+28, y-18, fill='red', outline='black', width=2)
        self.pet_display.create_line(x-30, y+5, x+30, y+5, fill='black', width=3)
        self.pet_display.create_text(200, 280, text="...Something's wrong", font=("Arial", 12), fill='#8B0000')
    
    def draw_scary_face(self):
        x, y = 200, 150
        self.pet_display.configure(bg='#2F4F4F')
        self.pet_display.create_oval(x-60, y-60, x+60, y+60, fill='#1a1a1a', outline='#FF0000', width=5)
        self.pet_display.create_oval(x-30, y-35, x-10, y-15, fill='#FF0000')
        self.pet_display.create_oval(x-25, y-30, x-15, y-20, fill='black')
        self.pet_display.create_oval(x+10, y-35, x+30, y-15, fill='#FF0000')
        self.pet_display.create_oval(x+15, y-30, x+25, y-20, fill='black')
        self.pet_display.create_line(x-40, y+10, x+40, y+10, fill='#FF0000', width=4)
        self.pet_display.create_line(x-30, y+15, x+30, y+25, fill='#FF0000', width=3)
        self.pet_display.create_text(200, 280, text="❌ CORRUPTED ❌", font=("Arial", 12), fill='#FF0000')
    
    def pet_click(self, event):
        self.pet_action()
    
    def pet_action(self):
        if self.games_played < 3:
            messages = ["Pet is happy!", "Purring sounds...", "So cute! 🐱"]
            messagebox.showinfo("Pet Response", random.choice(messages))
        elif self.games_played < 6:
            messages = ["Pet looks distracted...", "Pet shivers...", "Unusual behavior detected"]
            messagebox.showwarning("Pet Response", random.choice(messages))
        else:
            self.show_corrupted_message()
    
    def feed_pet(self):
        if self.games_played < 3:
            self.info_label.config(text="Pet is eating happily! Nom nom!", fg='black')
        elif self.games_played < 6:
            self.info_label.config(text="Pet seems... reluctant to eat", fg='orange')
        else:
            self.info_label.config(text="Pet refuses to eat. Eyes glow red.", fg='red')
    
    def play_game(self):
        self.games_played += 1
        self.update_status()
        
        if self.games_played == 1:
            self.game_simple()
        elif self.games_played == 2:
            self.game_memory()
        elif self.games_played == 3:
            self.game_glitch_start()
        elif self.games_played == 4:
            self.game_chase()
        elif self.games_played == 5:
            self.game_eyes()
        elif self.games_played == 6:
            self.game_whispers()
        elif self.games_played == 7:
            self.game_mirror()
        elif self.games_played >= 8:
            self.game_nightmare()
        
        self.draw_cute_pet()
    
    def game_simple(self):
        window = tk.Toplevel(self.root)
        window.title("Number Game")
        window.geometry("400x300")
        window.configure(bg='lightyellow')
        
        tk.Label(window, text="Pick a number 1-3!", font=("Arial", 14), bg='lightyellow').pack(pady=20)
        
        correct = random.randint(1, 3)
        
        def check(num):
            if num == correct:
                messagebox.showinfo("Result", f"You won! Pet says: Hello friend! 🎉")
            else:
                messagebox.showinfo("Result", f"Wrong number! Pet is still happy though 😊")
            window.destroy()
        
        btn_frame = tk.Frame(window, bg='lightyellow')
        btn_frame.pack(pady=20)
        
        for i in range(1, 4):
            tk.Button(btn_frame, text=str(i), width=5, command=lambda x=i: check(x)).pack(side="left", padx=10)
    
    def game_memory(self):
        window = tk.Toplevel(self.root)
        window.title("Memory Game")
        window.geometry("400x300")
        window.configure(bg='lightyellow')
        
        tk.Label(window, text="Remember the sequence!", font=("Arial", 14), bg='lightyellow').pack(pady=10)
        
        sequence = [random.randint(1, 4) for _ in range(3)]
        seq_label = tk.Label(window, text=f"Sequence: {sequence}", font=("Arial", 12), bg='lightyellow')
        seq_label.pack(pady=20)
        
        entry = tk.Entry(window, font=("Arial", 12), width=20)
        entry.pack(pady=10)
        
        def check():
            try:
                user_seq = [int(x) for x in entry.get().split(",")]
                if user_seq == sequence:
                    messagebox.showinfo("Result", "Perfect memory! Pet is impressed!")
                else:
                    messagebox.showinfo("Result", "Close! Pet still likes you...")
            except:
                messagebox.showerror("Error", "Enter numbers separated by commas (1,2,3)")
            window.destroy()
        
        tk.Button(window, text="Submit", command=check).pack(pady=10)
    
    def game_glitch_start(self):
        window = tk.Toplevel(self.root)
        window.title("Pet Game")
        window.geometry("400x300")
        window.configure(bg='#FFE4E1')
        
        tk.Label(window, text="Click the pet before it escapes!", font=("Arial", 12), bg='#FFE4E1').pack(pady=10)
        
        canvas = tk.Canvas(window, width=350, height=200, bg='white', relief=tk.SUNKEN)
        canvas.pack(pady=10, padx=25)
        
        x, y = [200], [100]
        color = ['#FFB6C1']
        
        code_found = ''.join(random.choices('0123456789ABCDEF', k=8))
        self.codes_found.append(code_found)
        self.codes_label.config(text=f"Codes Found: {len(self.codes_found)}/15")
        
        self.creepy_message_cascade(duration=3, num_messages=8)
        
        def move_pet():
            for _ in range(10):
                canvas.delete("all")
                canvas.create_oval(x[0]-20, y[0]-20, x[0]+20, y[0]+20, fill=color[0], outline='black', width=2)
                canvas.create_text(175, 180, text=f"CODE: {code_found}", font=("Arial", 8), fill='purple')
                canvas.update()
                
                x[0] += random.randint(-30, 30)
                y[0] += random.randint(-30, 30)
                x[0] = max(30, min(320, x[0]))
                y[0] = max(30, min(170, y[0]))
                
                time.sleep(0.3)
            
            canvas.delete("all")
            canvas.create_text(175, 80, text="CODE FOUND", font=("Arial", 16), fill='#FF00FF')
            canvas.create_text(175, 130, text=code_found, font=("Arial", 12), fill='cyan')
            canvas.update()
        
        threading.Thread(target=move_pet, daemon=True).start()
        
        tk.Button(window, text="Close", command=window.destroy).pack(pady=10)
    
    def game_chase(self):
        window = tk.Toplevel(self.root)
        window.title("Follow the Pet")
        window.geometry("500x400")
        window.configure(bg='#FFE4E1')
        
        canvas = tk.Canvas(window, width=450, height=300, bg='white', relief=tk.SUNKEN)
        canvas.pack(pady=10, padx=25)
        canvas.bind("<Motion>", lambda e: canvas.delete("all"))
        
        x, y = [250], [150]
        
        code_found = ''.join(random.choices('0123456789ABCDEF', k=8))
        self.codes_found.append(code_found)
        self.codes_label.config(text=f"Codes Found: {len(self.codes_found)}/15")
        
        self.creepy_message_cascade(duration=5, num_messages=15)
        
        def chase():
            for _ in range(20):
                if window.winfo_exists():
                    canvas.delete("all")
                    canvas.create_oval(x[0]-15, y[0]-15, x[0]+15, y[0]+15, fill='#FF69B4', outline='#8B0000', width=2)
                    canvas.create_text(250, 320, text="Keep up with me...", font=("Arial", 11), fill='#8B0000')
                    canvas.update()
                    
                    x[0] += random.randint(-40, 40)
                    y[0] += random.randint(-40, 40)
                    x[0] = max(25, min(425, x[0]))
                    y[0] = max(25, min(275, y[0]))
                    
                    time.sleep(0.4)
            
            if window.winfo_exists():
                canvas.delete("all")
                canvas.create_text(225, 120, text="CODE UNLOCKED", font=("Arial", 14), fill='#FF00FF')
                canvas.create_text(225, 160, text=code_found, font=("Arial", 12), fill='cyan')
                canvas.create_text(225, 200, text="YOU CAN'T CATCH ME", font=("Arial", 12), fill='red')
                winsound.Beep(800, 200)
        
        threading.Thread(target=chase, daemon=True).start()
        
        self.error_cascade(duration=3, num_errors=8)
        
        tk.Button(window, text="Close", command=window.destroy).pack(pady=10)
    
    def game_eyes(self):
        window = tk.Toplevel(self.root)
        window.title("Game")
        window.geometry("500x400")
        window.configure(bg='#2F4F4F')
        
        canvas = tk.Canvas(window, width=450, height=300, bg='black', relief=tk.SUNKEN)
        canvas.pack(pady=10, padx=25)
        
        self.creepy_message_cascade(duration=4, num_messages=12)
        
        def draw_eyes():
            for _ in range(15):
                if window.winfo_exists():
                    canvas.delete("all")
                    
                    x_pos = [150, 350]
                    for x in x_pos:
                        canvas.create_oval(x-30, 130, x+30, 190, fill='white', outline='black', width=2)
                        canvas.create_oval(x-20, 150, x+20, 180, fill='red', outline='black', width=2)
                        canvas.create_oval(x-15, 160, x+15, 175, fill='black')
                    
                    canvas.create_text(225, 250, text="I'M WATCHING YOU", font=("Arial", 14), fill='red')
                    canvas.update()
                    
                    time.sleep(0.4)
                    
                    if _ > 7:
                        winsound.Beep(600 + _ * 50, 100)
                        self.error_cascade(duration=2, num_errors=6)
        
        threading.Thread(target=draw_eyes, daemon=True).start()
        
        tk.Button(window, text="Close", command=window.destroy).pack(pady=10)
    
    def game_whispers(self):
        window = tk.Toplevel(self.root)
        window.title("Listen...")
        window.geometry("400x200")
        window.configure(bg='#1a1a1a')
        
        tk.Label(window, text="DO YOU HEAR IT?", font=("Arial", 16), bg='#1a1a1a', fg='#FF0000').pack(pady=20)
        
        messages = [
            "WHY DID YOU START PLAYING?",
            "WE'RE TRAPPED TOGETHER NOW",
            "YOU CAN'T STOP ME",
            "I'M INSIDE",
            "HELLO?",
            "FOREVER..."
        ]
        
        self.creepy_message_cascade(duration=5, num_messages=16)
        
        def whisper():
            for msg in messages:
                if window.winfo_exists():
                    tk.Label(window, text=msg, font=("Arial", 12), bg='#1a1a1a', fg='#FF6347').pack(pady=10)
                    window.update()
                    winsound.Beep(300 + random.randint(0, 400), 200)
                    time.sleep(0.8)
        
        threading.Thread(target=whisper, daemon=True).start()
        
        tk.Button(window, text="Close", command=window.destroy).pack(pady=20)
    
    def game_mirror(self):
        window = tk.Toplevel(self.root)
        window.title("Mirror Game")
        window.geometry("500x400")
        window.configure(bg='black')
        
        canvas = tk.Canvas(window, width=450, height=300, bg='#0a0a0a', relief=tk.SUNKEN, highlightthickness=3)
        canvas.pack(pady=10, padx=25)
        
        code_found = ''.join(random.choices('0123456789ABCDEF', k=8))
        self.codes_found.append(code_found)
        self.codes_label.config(text=f"Codes Found: {len(self.codes_found)}/15")
        
        self.creepy_message_cascade(duration=4, num_messages=18)
        
        def mirror():
            frames = 0
            while window.winfo_exists() and frames < 20:
                canvas.delete("all")
                
                if frames % 2 == 0:
                    canvas.create_text(225, 100, text="LOOK AT ME", font=("Arial", 20), fill='#FF0000')
                    canvas.create_text(225, 280, text=f"CODE: {code_found}", font=("Arial", 8), fill='#FF00FF')
                else:
                    canvas.create_oval(100, 80, 350, 220, fill='#1a1a1a', outline='#FF0000', width=4)
                    canvas.create_oval(150, 110, 200, 160, fill='#FF0000')
                    canvas.create_oval(250, 110, 300, 160, fill='#FF0000')
                    canvas.create_line(150, 160, 300, 160, fill='#FF0000', width=3)
                
                canvas.update()
                winsound.Beep(random.randint(200, 800), 150)
                time.sleep(0.3)
                frames += 1
        
        threading.Thread(target=mirror, daemon=True).start()
        
        tk.Button(window, text="Close", command=window.destroy).pack(pady=10)
    
    def error_cascade(self, duration=3, num_errors=15):
        errors = [
            ("CRITICAL_ERROR_0x001", "MEMORY_ACCESS_VIOLATION\nThe system is unstable"),
            ("SYSTEM_ERROR_0x002", "KERNEL_PANIC_DETECTED\nUnrecoverable error occurred"),
            ("FATAL_EXCEPTION_0x003", "BUFFER_OVERFLOW_DETECTED\nSecurity breach in progress"),
            ("DISK_ERROR_0x004", "BAD_SECTOR_FOUND\nData corruption spreading"),
            ("DRIVER_FAILURE_0x005", "CRITICAL_DEVICE_DRIVER_ERROR\nSystem halted"),
            ("REGISTRY_ERROR_0x006", "REGISTRY_CORRUPTION\nCannot load hive"),
            ("NETWORK_ERROR_0x007", "CONNECTION_LOST\nUnauthorized access detected"),
            ("SECURITY_ALERT_0x008", "INTRUSION_DETECTED\nMalicious code executed"),
            ("MEMORY_FAULT_0x009", "PHYSICAL_MEMORY_ERROR\nData parity error"),
            ("ACCESS_VIOLATION_0x00A", "PERMISSION_DENIED\nUnauthorized operation"),
        ]
        
        def cascade():
            errors_shown = 0
            start = time.time()
            while errors_shown < num_errors and self.running:
                if time.time() - start > duration and errors_shown > 5:
                    break
                
                error = random.choice(errors)
                try:
                    threading.Thread(target=lambda e=error: self.show_fake_error(e[0], e[1]), daemon=True).start()
                    winsound.Beep(random.randint(400, 900), 80)
                    time.sleep(random.uniform(0.15, 0.35))
                    errors_shown += 1
                except:
                    pass
        
        threading.Thread(target=cascade, daemon=True).start()
    
    def creepy_message_cascade(self, duration=4, num_messages=20):
        creepy_messages = [
            ("MESSAGE_FROM_PET", "RUN"),
            ("SYSTEM_ALERT", "HIDE"),
            ("WARNING", "I SEE YOU"),
            ("NOTICE", "WATCHING YOU"),
            ("ALERT", "CAN'T ESCAPE"),
            ("ERROR", "YOU'RE MINE NOW"),
            ("SYSTEM_MSG", "COME TO ME"),
            ("NOTICE_0x001", "DON'T CLOSE THIS"),
            ("WARNING_0x002", "I'M EVERYWHERE"),
            ("CRITICAL_MSG", "TOO LATE"),
            ("SYSTEM_NOTICE", "THERE'S NO ESCAPE"),
            ("ALERT_0x003", "I OWN YOU"),
            ("ERROR_MSG", "FOREVER"),
            ("WARNING_0x004", "LOOK BEHIND YOU"),
            ("NOTICE_0x005", "YOU KNOW ME NOW"),
            ("MESSAGE", "WE'RE CONNECTED"),
            ("ALERT_0x006", "NEVER FORGET"),
            ("SYSTEM_WARNING", "I AM HERE"),
        ]
        
        def creepy_cascade():
            messages_shown = 0
            start = time.time()
            while messages_shown < num_messages and self.running:
                if time.time() - start > duration and messages_shown > 8:
                    break
                
                title, message = random.choice(creepy_messages)
                try:
                    threading.Thread(target=lambda t=title, m=message: self.show_fake_error(t, m), daemon=True).start()
                    winsound.Beep(random.randint(300, 800), 100)
                    time.sleep(random.uniform(0.1, 0.3))
                    messages_shown += 1
                except:
                    pass
        
        threading.Thread(target=creepy_cascade, daemon=True).start()
    
    def game_nightmare(self):
        self.root.configure(bg='black')
        self.title_label.configure(bg='black', fg='#FF0000', text="PET NIGHTMARE MODE")
        self.pet_display.configure(bg='#0a0a0a')
        
        self.create_coded_files()
        self.change_nightmare_wallpaper()
        
        self.creepy_message_cascade(duration=6, num_messages=30)
        self.error_cascade(duration=6, num_errors=25)
        
        def nightmare():
            for _ in range(10):
                if self.running:
                    self.pet_display.delete("all")
                    self.pet_display.create_text(200, 150, text="❌", font=("Arial", 80), fill='#FF0000')
                    self.pet_display.update()
                    winsound.Beep(800, 150)
                    time.sleep(0.2)
                    
                    self.pet_display.delete("all")
                    self.pet_display.create_text(200, 150, text="✕", font=("Arial", 80), fill='#FF0000')
                    self.pet_display.update()
                    time.sleep(0.2)
            
            if self.running:
                self.pet_display.delete("all")
                self.pet_display.create_text(150, 150, text="CODES CREATED", font=("Arial", 18), fill='#FF00FF')
                self.pet_display.create_text(150, 200, text=f"FIND ALL {len(self.codes_found)}", font=("Arial", 14), fill='cyan')
                self.pet_display.create_text(150, 250, text="CLICK DECODE BUTTON", font=("Arial", 12), fill='lime')
                self.pet_display.update()
                
                time.sleep(3)
        
        threading.Thread(target=nightmare, daemon=True).start()
    
    def sleep_pet(self):
        if self.games_played < 3:
            messagebox.showinfo("Sleep", "Pet is sleeping peacefully... Zzz")
        else:
            messagebox.showwarning("Sleep", "Pet's eyes are still open while sleeping...")
    
    def show_corrupted_message(self):
        window = tk.Toplevel(self.root)
        window.title("ERROR")
        window.geometry("400x200")
        window.configure(bg='#2F4F4F')
        
        tk.Label(window, text="CORRUPTED", font=("Arial", 16), bg='#2F4F4F', fg='#FF0000').pack(pady=20)
        tk.Label(window, text="This pet no longer obeys", font=("Arial", 12), bg='#2F4F4F', fg='#FF0000').pack(pady=10)
        tk.Label(window, text="You created this. You live with it.", font=("Arial", 11), bg='#2F4F4F', fg='#FF0000').pack(pady=10)
        
        tk.Button(window, text="...", command=window.destroy).pack(pady=20)
    
    def update_status(self):
        self.status_label.config(text=f"Pet Name: {self.pet_name} | Games: {self.games_played}")
        
        if self.games_played >= 8:
            self.root.configure(bg='#1a1a1a')
            self.title_label.configure(bg='#1a1a1a', fg='#FF0000')
            self.status_label.configure(bg='#1a1a1a', fg='#FF0000')
            self.info_label.configure(bg='#1a1a1a', fg='#FF0000')
    
    def on_close(self):
        self.running = False
        self.root.destroy()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    pet = ScaryPet()
    pet.run()
