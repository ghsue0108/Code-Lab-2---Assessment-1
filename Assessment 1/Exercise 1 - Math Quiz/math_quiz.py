from tkinter import *
from tkinter import messagebox
import random

# these hold the state of the quiz
difficulty = 0
question_number = 0
score = 0
attempt = 1
number1 = 0
number2 = 0
operation = "+"
correct_answer = 0


# show the difficulty menu (and hide the other screens)
def displayMenu():
    quiz_frame.pack_forget()
    results_frame.pack_forget()
    menu_frame.pack(pady=30)


# gives a random number depending on the difficulty level
def randomInt(level):
    if level == 1:
        minimum = 1        # easy = single digit
        maximum = 9
    elif level == 2:
        minimum = 10       # moderate = double digit
        maximum = 99
    else:
        minimum = 1000     # advanced = 4 digits
        maximum = 9999
    return random.randint(minimum, maximum)


# randomly picks + or -
def decideOperation():
    choice = random.randint(1, 2)
    if choice == 1:
        return "+"
    else:
        return "-"


# shows the question on the screen and gets ready for the answer
def displayProblem(first_number, symbol, second_number):
    question_label.config(text=str(first_number) + " " + symbol + " " + str(second_number) + " =")
    progress_label.config(text="Question " + str(question_number + 1) + " of 10")
    score_label.config(text="Score: " + str(score))
    answer_entry.delete(0, END)
    answer_entry.focus()


# checks the answer, shows a message and returns True or False
def isCorrect(user_answer, right_answer, attempt_number):
    if user_answer == right_answer:
        feedback_label.config(text="Correct! Well done.", fg="green")
        return True
    else:
        if attempt_number == 1:
            feedback_label.config(text="Wrong! Try one more time.", fg="red")
        else:
            feedback_label.config(text="Wrong! The answer was " + str(right_answer), fg="red")
        return False


# shows the final score and a ranking
def displayResults(final_score):
    quiz_frame.pack_forget()
    results_frame.pack(pady=30)

    if final_score > 90:
        rank = "A+"
    elif final_score >= 80:
        rank = "A"
    elif final_score >= 70:
        rank = "B"
    elif final_score >= 60:
        rank = "C"
    elif final_score >= 50:
        rank = "D"
    else:
        rank = "F"

    final_score_label.config(text="Your score: " + str(final_score) + " / 100")
    rank_label.config(text="Your rank: " + rank)


# starts a new game when a difficulty button is clicked
def start_quiz(level):
    global difficulty, question_number, score
    difficulty = level
    question_number = 0
    score = 0
    menu_frame.pack_forget()
    quiz_frame.pack(pady=20)
    feedback_label.config(text="")
    new_question()


# makes a new question (or finishes if we've done 10)
def new_question():
    global number1, number2, operation, correct_answer, attempt

    if question_number == 10:
        displayResults(score)
        return

    attempt = 1
    number1 = randomInt(difficulty)
    number2 = randomInt(difficulty)
    operation = decideOperation()

    if operation == "+":
        correct_answer = number1 + number2
    else:
        correct_answer = number1 - number2

    displayProblem(number1, operation, number2)


# runs when the user clicks Submit
def submit_answer():
    global score, question_number, attempt

    answer_text = answer_entry.get().strip()

    # check the user actually typed a whole number (can start with a minus sign)
    if answer_text.startswith("-"):
        digits = answer_text[1:]
    else:
        digits = answer_text
    if digits.isdigit() == False:
        feedback_label.config(text="Please enter a whole number.", fg="red")
        return

    user_answer = int(answer_text)

    if isCorrect(user_answer, correct_answer, attempt):
        # 10 points first try, 5 points second try
        if attempt == 1:
            score = score + 10
        else:
            score = score + 5
        question_number = question_number + 1
        new_question()
    else:
        if attempt == 1:
            attempt = 2
            answer_entry.delete(0, END)
        else:
            # used both chances, move on to the next question
            question_number = question_number + 1
            new_question()
            # new_question clears the message area? no, so keep the "wrong" message showing
            feedback_label.config(text="Wrong! The answer was " + str(correct_answer), fg="red")


# lets the user press Enter instead of clicking Submit
def press_enter(event):
    submit_answer()


# the Play Again button
def play_again():
    displayMenu()


# the Quit button
def quit_program():
    window.destroy()


# ---------- make the window ----------
window = Tk()
window.title("Arithmetic Quiz")
window.geometry("500x450")

# ----- menu screen -----
menu_frame = Frame(window)

menu_title = Label(menu_frame, text="DIFFICULTY LEVEL", font=("Arial", 20, "bold"))
menu_title.pack(pady=15)

easy_button = Button(menu_frame, text="1. Easy", width=20, height=2,
                    font=("Arial", 12), command=lambda: start_quiz(1))
easy_button.pack(pady=5)

moderate_button = Button(menu_frame, text="2. Moderate", width=20, height=2,
                        font=("Arial", 12), command=lambda: start_quiz(2))
moderate_button.pack(pady=5)

advanced_button = Button(menu_frame, text="3. Advanced", width=20, height=2,
                        font=("Arial", 12), command=lambda: start_quiz(3))
advanced_button.pack(pady=5)

# ----- quiz screen -----
quiz_frame = Frame(window)

progress_label = Label(quiz_frame, text="", font=("Arial", 12))
progress_label.pack(pady=5)

score_label = Label(quiz_frame, text="", font=("Arial", 12))
score_label.pack(pady=5)

question_label = Label(quiz_frame, text="", font=("Arial", 28, "bold"))
question_label.pack(pady=20)

answer_entry = Entry(quiz_frame, font=("Arial", 18), width=10, justify="center")
answer_entry.pack(pady=10)
answer_entry.bind("<Return>", press_enter)

submit_button = Button(quiz_frame, text="Submit", width=15, height=2,
                    font=("Arial", 12), command=submit_answer)
submit_button.pack(pady=10)

feedback_label = Label(quiz_frame, text="", font=("Arial", 13))
feedback_label.pack(pady=10)

# ----- results screen -----
results_frame = Frame(window)

results_title = Label(results_frame, text="QUIZ FINISHED!", font=("Arial", 20, "bold"))
results_title.pack(pady=15)

final_score_label = Label(results_frame, text="", font=("Arial", 16))
final_score_label.pack(pady=10)

rank_label = Label(results_frame, text="", font=("Arial", 16, "bold"))
rank_label.pack(pady=10)

play_again_button = Button(results_frame, text="Play Again", width=20, height=2,
                        font=("Arial", 12), command=play_again)
play_again_button.pack(pady=10)

quit_button = Button(results_frame, text="Quit", width=20, height=2,
                    font=("Arial", 12), command=quit_program)
quit_button.pack(pady=5)

# start by showing the menu
displayMenu()

window.mainloop()