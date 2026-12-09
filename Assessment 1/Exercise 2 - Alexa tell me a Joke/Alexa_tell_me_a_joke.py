from tkinter import *
import random

# open the file and read all the jokes
file = open("Exercise 2 - Alexa tell me a Joke/randomJokes.txt", "r")
lines = file.readlines()
file.close()

# these lists hold the setups and punchlines, same position = same joke
setups = []
punchlines = []

for line in lines:
    line = line.strip()
    if line == "":
        continue

    # some lines might start with "- " so take that off
    if line.startswith("- "):
        line = line[2:]

    # split at the question mark (only the first one)
    parts = line.split("?", 1)
    if len(parts) == 2:
        setups.append(parts[0] + "?")   # put the question mark back on
        punchlines.append(parts[1])

# this stores which joke we are on, -1 means no joke picked yet
current_joke = -1


# pick a random joke and show the setup
def tell_joke():
    global current_joke
    current_joke = random.randint(0, len(setups) - 1)
    setup_label.config(text=setups[current_joke])
    punchline_label.config(text="")


# show the punchline for the current joke
def show_punchline():
    if current_joke == -1:
        punchline_label.config(text="Click 'Alexa tell me a Joke' first!")
    else:
        punchline_label.config(text=punchlines[current_joke])


# next joke does the same as the first button
def next_joke():
    tell_joke()


# close the program
def quit_program():
    window.destroy()


# make the window
window = Tk()
window.title("Joke Assistant")
window.geometry("600x450")

title_label = Label(window, text="Joke Assistant", font=("Arial", 20, "bold"))
title_label.pack(pady=15)

alexa_button = Button(window, text="Alexa tell me a Joke", width=25, height=2,
                    font=("Arial", 12), command=tell_joke)
alexa_button.pack(pady=10)

# the setup shows here (wraplength makes long jokes go onto the next line)
setup_label = Label(window, text="", font=("Arial", 14), wraplength=500)
setup_label.pack(pady=15)

punchline_button = Button(window, text="Show Punchline", width=25, height=2,
                        font=("Arial", 12), command=show_punchline)
punchline_button.pack(pady=10)

# the punchline shows here, under the setup
punchline_label = Label(window, text="", font=("Arial", 14, "bold"), wraplength=500)
punchline_label.pack(pady=15)

next_button = Button(window, text="Next Joke", width=25, height=2,
                    font=("Arial", 12), command=next_joke)
next_button.pack(pady=10)

quit_button = Button(window, text="Quit", width=25, height=2,
                    font=("Arial", 12), command=quit_program)
quit_button.pack(pady=10)

window.mainloop()
