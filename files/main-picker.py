import tkinter as tk
import random

choices = ["yes", "no"]

def spin():
    winner = random.choice(choices)
    output.config(text=winner)

window = tk.Tk()
window.geometry("250x100")
window.config(bg="#0F181E")
window.resizable(False, False)
window.title("~Yes~No~")

output = tk.Label(
    window,
    font=("Consolas", 11, "bold"),
    bg="#0F172A",
    fg="#38BDF8"
)
output.pack(pady=20)

button = tk.Button(
    window,
    command=spin,
    text="Spin",
    bg="#0F181E",
    activebackground="#0F181E",
    fg="#ffffff",
    activeforeground="#ffff3f",
    cursor="hand2"
)
window.bind("<Return>", lambda event: button.invoke())

button.pack(pady=10)




window.mainloop()
