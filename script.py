import time
import tkinter as tk
from tkinter import messagebox

def show_popup():
    root = tk.Tk()
    root.withdraw()  # hide main window
    messagebox.showinfo("Reminder", "Stand up and stretch! 💪")
    root.destroy()

while True:
    time.sleep(1800)  # 1800 seconds = 30 minutes
    show_popup()