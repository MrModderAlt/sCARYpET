import tkinter as tk
from tkinter import ttk
import subprocess
import os

class Launcher:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Game Launcher")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)
        
        title = ttk.Label(frame, text="HORROR GAMES", font=("Arial", 24, "bold"))
        title.pack(pady=20)
        
        desc = ttk.Label(frame, text="Select a game to play.", 
                        font=("Arial", 10), justify="center")
        desc.pack(pady=10)
        
        separator = ttk.Separator(frame, orient='horizontal')
        separator.pack(fill='x', pady=10)
        
        tk.Label(frame, text="HORROR GAME", font=("Arial", 12, "bold")).pack(pady=5)
        tk.Label(frame, text="A fake virus experience.", font=("Arial", 9)).pack()
        
        button_frame1 = ttk.Frame(frame)
        button_frame1.pack(pady=10)
        ttk.Button(button_frame1, text="START", command=self.start_horror_game).pack(side="left", padx=5)
        
        separator2 = ttk.Separator(frame, orient='horizontal')
        separator2.pack(fill='x', pady=10)
        
        tk.Label(frame, text="SCARY PET", font=("Arial", 12, "bold")).pack(pady=5)
        tk.Label(frame, text="A cute pet that gets scary as you play.", font=("Arial", 9)).pack()
        
        button_frame2 = ttk.Frame(frame)
        button_frame2.pack(pady=10)
        ttk.Button(button_frame2, text="START", command=self.start_scary_pet).pack(side="left", padx=5)
        
        separator3 = ttk.Separator(frame, orient='horizontal')
        separator3.pack(fill='x', pady=10)
        
        ttk.Button(frame, text="EXIT", command=self.root.quit).pack(pady=10)
        
        warning = ttk.Label(frame, text="⚠ FOR ENTERTAINMENT ONLY", 
                           font=("Arial", 8), foreground="red")
        warning.pack(pady=10)
        
    def start_horror_game(self):
        script_path = os.path.join(os.path.dirname(__file__), 'horror_game.py')
        subprocess.Popen(['python', script_path])
        self.root.quit()
    
    def start_scary_pet(self):
        script_path = os.path.join(os.path.dirname(__file__), 'scary_pet.py')
        subprocess.Popen(['python', script_path])
        self.root.quit()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    launcher = Launcher()
    launcher.run()
