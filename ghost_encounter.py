import tkinter as tk
from tkinter import Canvas
import threading
import time
import winsound
import os
import json

class GhostEncounter:
    def __init__(self):
        self.root = tk.Tk()
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.configure(bg='black')
        self.running = True
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        self.canvas = Canvas(self.root, bg='black', highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)
        
        self.ghost_x = 0
        self.ghost_y = 0
        self.ghost_size = 100
        
    def play_creepy_sound(self):
        try:
            frequencies = [
                (200, 300), (150, 400), (100, 500),
                (250, 300), (180, 400), (120, 500),
                (300, 250), (160, 350), (140, 400),
            ]
            for freq, dur in frequencies:
                if self.running:
                    winsound.Beep(freq, dur)
                    time.sleep(0.2)
        except:
            pass
    
    def draw_ghost(self, x, y, opacity=1.0):
        self.canvas.delete("all")
        
        color = f'#{int(200 * opacity):02x}{int(200 * opacity):02x}{int(255 * opacity):02x}'
        
        self.canvas.create_oval(x - 40, y - 50, x + 40, y + 50, fill=color, outline='white', width=3)
        self.canvas.create_oval(x - 30, y - 30, x - 15, y - 15, fill='black')
        self.canvas.create_oval(x + 15, y - 30, x + 30, y - 15, fill='black')
        self.canvas.create_oval(x - 25, y + 10, x - 10, y + 25, fill='black')
        self.canvas.create_oval(x + 10, y + 10, x + 25, y + 25, fill='black')
        
        self.canvas.create_text(640, 100, text="WELCOME BACK", font=("Arial", 40), fill='red')
        self.canvas.create_text(640, 150, text="I WAS WAITING FOR YOU", font=("Arial", 24), fill='#FF6347')
        
    def animate_ghost_entrance(self):
        self.play_creepy_sound()
        
        start_x = 1280
        start_y = 360
        end_x = 640
        end_y = 360
        
        for i in range(60):
            if self.running:
                progress = i / 60
                current_x = start_x + (end_x - start_x) * progress
                current_y = start_y + (end_y - start_y) * progress * 0.3
                opacity = min(1.0, progress)
                
                self.draw_ghost(int(current_x), int(current_y), opacity)
                self.canvas.update()
                
                winsound.Beep(200 + int(i * 2), 50)
                time.sleep(0.05)
    
    def animate_ghost_scream(self):
        for _ in range(20):
            if self.running:
                self.canvas.delete("all")
                
                offset = ((_ % 4) - 1) * 20
                self.draw_ghost(640 + offset, 360)
                
                self.canvas.create_text(640, 500, text="I WILL NEVER LET YOU GO", 
                                       font=("Arial", 20), fill='#FF0000')
                self.canvas.update()
                
                winsound.Beep(500 + _ * 30, 100)
                time.sleep(0.2)
    
    def animate_ghost_chase(self):
        ghost_x = 640
        ghost_y = 360
        
        for _ in range(40):
            if self.running:
                self.canvas.delete("all")
                
                ghost_x = 640 + ((_ % 40) - 20) * 3
                ghost_y = 360 + ((_ // 10) * 10)
                
                self.draw_ghost(ghost_x, ghost_y)
                self.canvas.create_text(640, 50, text="YOU CAN'T ESCAPE ME", 
                                       font=("Arial", 28), fill='red')
                self.canvas.update()
                
                winsound.Beep(300 + (_ * 10), 80)
                time.sleep(0.1)
    
    def animate_ghost_fade(self):
        for i in range(60, 0, -1):
            if self.running:
                opacity = i / 60
                self.draw_ghost(640, 360, opacity)
                self.canvas.create_text(640, 500, text="UNTIL WE MEET AGAIN...", 
                                       font=("Arial", 20), fill='#FF6347')
                self.canvas.update()
                
                if i % 3 == 0:
                    winsound.Beep(150 + (i * 2), 50)
                
                time.sleep(0.05)
    
    def run_encounter(self):
        time.sleep(2)
        
        self.animate_ghost_entrance()
        time.sleep(1)
        
        self.animate_ghost_scream()
        time.sleep(1)
        
        self.animate_ghost_chase()
        time.sleep(1)
        
        self.animate_ghost_fade()
        time.sleep(1)
        
        self.on_close()
    
    def on_close(self):
        self.running = False
        try:
            self.root.destroy()
        except:
            pass
    
    def start(self):
        threading.Thread(target=self.run_encounter, daemon=True).start()
        try:
            self.root.mainloop()
        except:
            pass

def check_and_run_ghost():
    config_file = os.path.join(os.path.expanduser('~'), '.horror_game_config.json')
    
    try:
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                config = json.load(f)
            
            if config.get('shutdown_triggered', False):
                config['shutdown_triggered'] = False
                with open(config_file, 'w') as f:
                    json.dump(config, f)
                
                encounter = GhostEncounter()
                encounter.start()
                return True
    except:
        pass
    
    return False

if __name__ == "__main__":
    check_and_run_ghost()
