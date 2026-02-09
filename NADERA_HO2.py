import tkinter as tk

window = tk.Tk()
window.title("April Jane S. Nadera")
window.geometry("600x600")
window.configure(bg="pink")

title = tk.Label(
    window,
    text="Student Profile",
    font=("Arial", 32, "bold"),
    bg="pink",
    fg="black"
)
title.pack(pady=20)

frame = tk.Frame(window, bg="pink")
frame.pack(anchor="w", padx=50)

details = [
    "Name : April Jane S. Nadera",
    "Age : 20 years old",
    "Birthday : April 1, 2005",
    "Motto :  "
]

for text in details:
    label = tk.Label(
        frame,
        text=text,
        font=("Arial", 15),
        bg="pink",
        fg="black",
        anchor="w"
    )
    label.pack(fill="x", pady=5)

motto = tk.Label(
    window,
    text="It always seems impossible until it's done.",
    font=("Arial", 14, "italic"),
    bg="pink",
    fg="black",
    wraplength=500,
    justify="center"
)
motto.pack(padx=80, pady=30)

window.mainloop()
