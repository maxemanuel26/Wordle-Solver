
with open("wordle_words.txt", "r") as wordle_words:
    word_list = [word.strip() for word in wordle_words.readlines()]


def menu():
    letter = input("Enter letter: ").upper()
    letter = letter_validation(letter)
    colour = input(f"Enter the colour of {letter} (green,yellow,grey): ").lower()
    colour = colour_validation(colour, letter)
    return colour, letter


def letter_validation(letter):
    if len(letter) != 1 or letter.isalpha() == False:
        print(f"{letter} is invalid")
        letter = input("Enter letter: ").upper()
        return letter_validation(letter)
    else:
        return letter


def colour_validation(colour, letter):
    if colour not in ("green", "yellow", "grey"):
        print(f"{colour} is invalid")
        colour = input(f"Enter the colour of {letter} (green,yellow,grey): ").lower()
        return colour_validation(colour, letter)
    else:
        return colour


def grey(letter):
    newlist = []
    for word in word_list:
        if letter not in word.upper():
            newlist.append(word)
    return newlist


def green(letter):
    newlist = []
    position = int(input(f"which position (1/2/3/4/5) is {letter} in: "))
    position -= 1
    for word in word_list:
        if word[position].upper() == letter:
            newlist.append(word)
    return newlist


def yellow(letter):
    newlist = []
    position = int(input(f"which position (1/2/3/4/5) is {letter} in: "))
    position -= 1
    for word in word_list:
        if letter in word.upper() and word[position].upper() != letter:
            newlist.append(word)
    return newlist

play = True
while play:
    colour, letter = menu()
    if colour == "grey":
        word_list = grey(letter)
    elif colour == "green":
        word_list = green(letter)
    elif colour == "yellow":
        word_list = yellow(letter)

    print("\n", word_list, "\n\n")




