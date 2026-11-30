
import tkinter as tk
from tkinter import messagebox
import random

# ================= COLORS =================

BG = "#101426"
CARD = "#1B2340"
PURPLE = "#8B5CF6"
WHITE = "#FFFFFF"
GREY = "#AAB2D5"
GREEN = "#22C55E"
RED = "#EF4444"
YELLOW = "#FACC15"

# ================= WORDS =================

WORDS = {
    "PYTHON": "Programming - A popular programming language",
    "COMPUTER": "Technology - An electronic machine",
    "KEYBOARD": "Technology - Used for typing",
    "INTERNET": "Technology - A worldwide network",
    "DEVELOPER": "Programming - A person who creates software",
    "DATABASE": "Programming - Stores organized information",
    "ALGORITHM": "Programming - Step by step problem solving",
    "SOFTWARE": "Technology - Programs used by computers",
    "ELEPHANT": "Animals - A large animal with a trunk",
    "BUTTERFLY": "Animals - A colourful flying insect",
    "GIRAFFE": "Animals - An animal with a long neck",
    "RAINBOW": "Nature - Appears after rain",
    "MOUNTAIN": "Nature - A very high landform",
    "TEACHER": "Education - A person who teaches",
    "LIBRARY": "Education - A place full of books",
    "PLANET": "Science - Earth is one of these",
    "GUITAR": "Music - A musical instrument",
    "HOSPITAL": "Health - A place where doctors work",
    "NOTEBOOK": "Education - Used for writing notes",
    "SCIENCE": "Education - Study of the natural world"
}

# ================= VARIABLES =================

score = 0
attempts = 6
guessed_letters = []
secret_word = ""
previous_word = ""
game_over = False

# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("HANGMAN - PRO EDITION")
root.configure(bg=BG)

# Maximize window on Windows
root.state("zoomed")
root.minsize(800, 600)

# ================= HEADER =================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", pady=(8, 3))

tk.Label(
    header,
    text="HANGMAN",
    font=("Segoe UI", 27, "bold"),
    bg=BG,
    fg=PURPLE
).pack()

tk.Label(
    header,
    text="THE ULTIMATE WORD GUESSING CHALLENGE",
    font=("Segoe UI", 9, "bold"),
    bg=BG,
    fg=GREY
).pack(pady=2)

# ================= SCORE =================

score_frame = tk.Frame(
    root,
    bg=CARD,
    padx=20,
    pady=6
)
score_frame.pack(fill="x", padx=25, pady=5)

tk.Label(
    score_frame,
    text="YOUR SCORE",
    font=("Segoe UI", 10, "bold"),
    bg=CARD,
    fg=GREY
).pack(side="left")

score_label = tk.Label(
    score_frame,
    text="0",
    font=("Segoe UI", 17, "bold"),
    bg=CARD,
    fg=GREEN
)
score_label.pack(side="left", padx=12)

# ================= MAIN AREA =================

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=8
)

# ================= LEFT PANEL =================

left_panel = tk.Frame(
    main_frame,
    bg=CARD,
    padx=10,
    pady=10
)
left_panel.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 8)
)

tk.Label(
    left_panel,
    text="HANGMAN VISUAL",
    font=("Segoe UI", 13, "bold"),
    bg=CARD,
    fg=WHITE
).pack(pady=5)

canvas = tk.Canvas(
    left_panel,
    width=300,
    height=270,
    bg="#182238",
    highlightthickness=0
)
canvas.pack(pady=8)

# ================= DRAW HANGMAN =================

def draw_hangman():

    canvas.delete("all")

    canvas.create_line(
        35, 245, 260, 245,
        fill=WHITE, width=4
    )

    canvas.create_line(
        80, 245, 80, 25,
        fill=WHITE, width=4
    )

    canvas.create_line(
        80, 25, 190, 25,
        fill=WHITE, width=4
    )

    canvas.create_line(
        190, 25, 190, 55,
        fill=WHITE, width=4
    )

    parts = [
        lambda: canvas.create_oval(
            170, 55, 210, 95,
            outline=RED, width=3
        ),
        lambda: canvas.create_line(
            190, 95, 190, 155,
            fill=RED, width=3
        ),
        lambda: canvas.create_line(
            190, 110, 150, 135,
            fill=RED, width=3
        ),
        lambda: canvas.create_line(
            190, 110, 230, 135,
            fill=RED, width=3
        ),
        lambda: canvas.create_line(
            190, 155, 155, 205,
            fill=RED, width=3
        ),
        lambda: canvas.create_line(
            190, 155, 225, 205,
            fill=RED, width=3
        )
    ]

    for i in range(6 - attempts):
        parts[i]()

# ================= RIGHT PANEL =================

right_panel = tk.Frame(
    main_frame,
    bg=CARD,
    padx=15,
    pady=10
)
right_panel.pack(
    side="right",
    fill="both",
    expand=True,
    padx=(8, 0)
)

tk.Label(
    right_panel,
    text="GUESS THE WORD",
    font=("Segoe UI", 17, "bold"),
    bg=CARD,
    fg=WHITE
).pack(pady=5)

hint_label = tk.Label(
    right_panel,
    text="HINT:",
    font=("Segoe UI", 10),
    bg=CARD,
    fg=YELLOW,
    wraplength=350
)
hint_label.pack(pady=5)

word_label = tk.Label(
    right_panel,
    text="",
    font=("Segoe UI", 25, "bold"),
    bg=CARD,
    fg=GREEN
)
word_label.pack(pady=12)

attempt_label = tk.Label(
    right_panel,
    text="CHANCES LEFT: 6",
    font=("Segoe UI", 12, "bold"),
    bg=CARD,
    fg=GREEN
)
attempt_label.pack(pady=5)

guessed_label = tk.Label(
    right_panel,
    text="GUESSED: None",
    font=("Segoe UI", 10),
    bg=CARD,
    fg=GREY,
    wraplength=350
)
guessed_label.pack(pady=5)

result_label = tk.Label(
    right_panel,
    text="GOOD LUCK!",
    font=("Segoe UI", 11, "bold"),
    bg=CARD,
    fg=PURPLE
)
result_label.pack(pady=5)

# ================= INPUT =================

guess_entry = tk.Entry(
    right_panel,
    font=("Segoe UI", 15),
    width=18,
    justify="center",
    bg="#293352",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
guess_entry.pack(pady=10, ipady=6)

# ================= UPDATE DISPLAY =================

def update_display():

    display = " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )

    word_label.config(text=display)

    guessed_label.config(
        text="GUESSED: " +
        (", ".join(guessed_letters) if guessed_letters else "None")
    )

    attempt_label.config(
        text=f"CHANCES LEFT: {attempts}",
        fg=GREEN if attempts > 2 else RED
    )

# ================= END GAME =================

def end_game(won):

    global score, game_over

    game_over = True

    guess_button.config(state="disabled")

    if won:

        score += 10
        score_label.config(text=str(score))

        result_label.config(
            text="YOU WON! +10 POINTS",
            fg=GREEN
        )

        messagebox.showinfo(
            "Congratulations!",
            f"You guessed the word!\n\nWORD: {secret_word}\nSCORE: +10"
        )

    else:

        word_label.config(text=" ".join(secret_word))

        result_label.config(
            text="GAME OVER!",
            fg=RED
        )

        messagebox.showinfo(
            "Game Over",
            f"Correct Word: {secret_word}"
        )

# ================= GUESS WORD =================

def guess_word(event=None):

    global attempts

    if game_over:
        return

    guess = guess_entry.get().strip().upper()
    guess_entry.delete(0, tk.END)

    if not guess.isalpha():

        result_label.config(
            text="Enter valid letters only!",
            fg=RED
        )
        return

    # FULL WORD GUESS

    if len(guess) > 1:

        if guess == secret_word:

            guessed_letters.clear()
            guessed_letters.extend(secret_word)

            update_display()
            end_game(True)
            return

        else:

            attempts -= 1

            result_label.config(
                text="Wrong Word! Try Again",
                fg=RED
            )

    # SINGLE LETTER GUESS

    else:

        if guess in guessed_letters:

            result_label.config(
                text="Already Guessed!",
                fg=YELLOW
            )
            return

        guessed_letters.append(guess)

        if guess in secret_word:

            result_label.config(
                text="Correct Guess!",
                fg=GREEN
            )

        else:

            attempts -= 1

            result_label.config(
                text="Wrong Guess!",
                fg=RED
            )

    draw_hangman()
    update_display()

    if all(letter in guessed_letters for letter in secret_word):

        end_game(True)

    elif attempts == 0:

        end_game(False)

# ================= GUESS BUTTON =================

guess_button = tk.Button(
    right_panel,
    text="GUESS",
    command=guess_word,
    font=("Segoe UI", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#7042D8",
    relief="flat",
    cursor="hand2",
    padx=30,
    pady=7
)
guess_button.pack(pady=7)

guess_entry.bind("<Return>", guess_word)

# ================= NEW GAME =================

def new_game():

    global secret_word, previous_word
    global attempts, guessed_letters, game_over

    available_words = [
        word for word in WORDS
        if word != previous_word
    ]

    secret_word = random.choice(available_words)
    previous_word = secret_word

    attempts = 6
    guessed_letters = []
    game_over = False

    hint_label.config(
        text="HINT: " + WORDS[secret_word]
    )

    result_label.config(
        text="GOOD LUCK! YOU CAN DO IT!",
        fg=PURPLE
    )

    guess_entry.delete(0, tk.END)

    guess_button.config(state="normal")

    draw_hangman()
    update_display()

    guess_entry.focus_set()

# ================= TRY AGAIN BUTTON =================

try_again_button = tk.Button(
    right_panel,
    text="↻  TRY AGAIN",
    command=new_game,
    font=("Segoe UI", 12, "bold"),
    bg=GREEN,
    fg=BG,
    activebackground="#16A34A",
    relief="flat",
    cursor="hand2",
    padx=35,
    pady=9
)
try_again_button.pack(pady=8)

# ================= FOOTER =================

footer = tk.Label(
    root,
    text="PYTHON PROJECT  |  HANGMAN PRO EDITION",
    font=("Segoe UI", 9),
    bg=BG,
    fg=GREY
)
footer.pack(pady=6)

# ================= START GAME =================

new_game()

root.mainloop()
