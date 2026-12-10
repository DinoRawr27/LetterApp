import os
import sys
import tkinter as tk
import webbrowser
from urllib.parse import quote

# COLORS
BG = "#FFF5E9"
PINK = "#F6DCE2"
RED = "#C94C4C"
BROWN = "#59443B"
WHITE = "#FFFFFF"

# MAIN WINDOW
root = tk.Tk()
root.title("For you my lovee, mwah")
root.geometry("430x580")
root.configure(bg=BG)
root.resizable(False, False)

# LOAD SNOOPY IMAGE
def resource_path(filename):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, filename)

snoopy_image = tk.PhotoImage(file=resource_path("snoopy.png"))
snoopy_image = snoopy_image.subsample(3, 3)


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


# WELCOME SCREEN
def welcome_screen():
    clear_window()

    tk.Label(
        root,
        text="♡  A LITTLE SOMETHING  ♡",
        font=("Georgia", 11, "bold"),
        bg=BG,
        fg=RED
    ).pack(pady=(35, 15))

    tk.Label(
        root,
        text="Hi, Bebee!",
        font=("Georgia", 32, "bold"),
        bg=BG,
        fg=BROWN
    ).pack(pady=5)

    # SNOOPY IMAGE
    picture = tk.Label(
        root,
        image=snoopy_image,
        bg=BG,
        borderwidth=0
    )
    picture.pack(pady=15)

    tk.Label(
        root,
        text="I made a little something for you.",
        font=("Georgia", 13),
        bg=BG,
        fg=BROWN
    ).pack(pady=8)

    tk.Label(
        root,
        text="A small reminder of how special you are. ♡",
        font=("Georgia", 10),
        bg=BG,
        fg=BROWN
    ).pack(pady=5)

    tk.Button(
        root,
        text="OPEN YOUR LETTER ♡",
        font=("Arial", 11, "bold"),
        bg=RED,
        fg=WHITE,
        activebackground="#A83B3B",
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        command=letter_screen,
        padx=20,
        pady=12
    ).pack(pady=35)

    tk.Label(
        root,
        text="made with love, just for you.",
        font=("Georgia", 9, "italic"),
        bg=BG,
        fg=RED
    ).pack(side="bottom", pady=20)


# LETTER SCREEN
def letter_screen():
    clear_window()

    tk.Label(
        root,
        text="♡ A LETTER FOR YOU ♡",
        font=("Georgia", 12, "bold"),
        bg=BG,
        fg=RED
    ).pack(pady=(30, 15))

    tk.Label(
        root,
        text="Hi, Bebee!",
        font=("Georgia", 27, "bold"),
        bg=BG,
        fg=BROWN
    ).pack(pady=5)

    message = (
        "I still dedicate this song to you —\n"
        "Yours by Justin Vasquez.\n\n"

        "Remember the last time I made you\n"
        "a little website? Well, here I am\n"
        "again, making another little\n"
        "something for you.\n\n"

        "I guess I just enjoy finding little\n"
        "ways to make you smile. Even if it's\n"
        "something simple like this, I hope\n"
        "you can feel how much love I put\n"
        "into making it.\n\n"

        "If I were Capy, Snop, or Snoopy, I'd probably spend\n"
        "my days lying on my owner,\n"
        "daydreaming about you.\n\n"

        "Thank you for being my coming into my lifee\n"
        "Bebee ♡"
    )

    tk.Label(
        root,
        text=message,
        font=("Georgia", 11),
        bg=BG,
        fg=BROWN,
        justify="center",
        wraplength=365
    ).pack(pady=10)

    # SONG BUTTON
    tk.Button(
        root,
        text="♫  LISTEN TO OUR SONGG",
        font=("Arial", 10, "bold"),
        bg=RED,
        fg=WHITE,
        activebackground="#A83B3B",
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=10,
        command=lambda: webbrowser.open(
            "https://www.youtube.com/watch?v=c-NNMb1DhUE&list=RDc-NNMb1DhUE&start_radio=1"
            + quote("Yours Justin Vasquez")
        )
    ).pack(pady=12)

    # BACK BUTTON
    tk.Button(
        root,
        text="BACK TO THE BEGINNING",
        font=("Arial", 9),
        bg=PINK,
        fg=BROWN,
        relief="flat",
        cursor="hand2",
        command=welcome_screen,
        padx=12,
        pady=7
    ).pack(pady=5)


# START APPLICATION
welcome_screen()

root.mainloop()
