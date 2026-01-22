from tkinter import *

with open("wordle_words.txt", "r") as wordle_words:
    word_list = []
    for word in wordle_words.readlines():
        word_list.append(word.strip().upper())

window = Tk()
window.title("Wordle Solver by Max Emanuel")
window.config(padx=20, pady=20, background="#121213")

grey = "#787C7F"
yellow = "#C8B653"
green = "#6CA965"

def change_colour(btn):
    current_colour = btn.cget("bg")
    if current_colour == grey:
        btn.config(bg=yellow)
    elif current_colour == yellow:
        btn.config(bg=green)
    else:
        btn.config(bg=grey)


def set_word():
    word = word_input.get().upper()
    word_input.delete(0, END)
    if len(word) != 5:
        words_left.config(text="Word must be 5 letters long!!!")
    elif word.isalpha() == False:
        words_left.config(text="Only letters are allowed!!!")
    else:
        words_left.config(text="Words left: ...")
        for x in range(5):
            buttons[x].config(text=word[x])


def solve():
    global word_list
    for x in range(5):
        new_list = []
        character = buttons[x].cget("text")
        colour = buttons[x].cget("bg")

        if colour == green:
            for word in word_list:
                if word[x] == character:
                    new_list.append(word)
        elif colour == yellow:
            for word in word_list:
                if character in word and word[x] != character:
                    new_list.append(word)
        elif colour == grey:
            for word in word_list:
                if character not in word:
                    new_list.append(word)
        word_list = new_list

    print(f"Remaining words ({len(word_list)}):", word_list)
    words_left.config(text=f"Words left: {len(word_list)}")



title = Label(window, text="WORDLE SOLVER", font=("Arial", 25, "bold"), bg="#121213", fg="white")
title.grid(row=0, column=0, columnspan=5, pady=(0, 20))

buttons = []
for x in range(5):
    button = Button(window, text="", font=("Arial", 20, "bold"), width=3, height=1, fg="white", bg=grey,)
    button.config(command=lambda btn=button: change_colour(btn))
    button.grid(row=1, column=x, padx=3)
    buttons.append(button)

word_input = Entry(window, font=("Arial", 15), justify="center", width=15)
word_input.grid(row=2, column=0, columnspan=5, pady=20)

set_button = Button(window, text="SET", command=set_word, bg="#818384", fg="white")
set_button.grid(row=3, column=0, columnspan=2, sticky="ew")

solve_button = Button(window, text="SOLVE", command=solve, bg=green, fg="white")
solve_button.grid(row=3, column=3, columnspan=2, sticky="ew")

words_left = Label(window, text="Words left: ...", bg="#121213", fg="white")
words_left.grid(row=4, column=0, columnspan=5, pady=10)

window.mainloop()