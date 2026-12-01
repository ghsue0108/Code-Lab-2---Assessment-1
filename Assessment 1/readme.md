Math Quiz is an application that generates 10 random addition and subtraction questions with three difficulty levels: Easy, Moderate, and Advanced.

The three main functions of this program are:

1. randomInt(level): this function is responsible for generating random numbers based on difficulty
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

2. new_question(): this function is responsible for generating the questions and controls the quiz progression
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

3. submit_answer(): this function is responsible for handling user answers and scoring and this is easily the most important function in this program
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

These three are the ones that control the main gameplay loop of the quiz.
First, randomInt() will generate two random numbers based on the difficulty, These numbers would then be used by new_question(), which will then select an operation, calculate the correct answer, and display the question on the screen.

Once the user submits an answer, submit_answer() checks whether the input is valid and compares it with the correct answer. It updates the score next, check user attempts and moves to the next question by calling new_question()again. submit_answer() basically controls the progression of the program.


Alexa_tell_me_a_joke is a program that takes a joke from an external file and chooses randomly from there.

The three main functions are

1. tell_joke() this function selects and displays a random joke setup.

def tell_joke():
    global current_joke
    current_joke = random.randint(0, len(setups) - 1)
    setup_label.config(text=setups[current_joke])
    punchline_label.config(text="")

2. show_punchline() this function retrieves and displays the matching punchline in the current_joke function
def show_punchline():
    if current_joke == -1:
        punchline_label.config(text="Click 'Alexa tell me a Joke' first!")
    else:
        punchline_label.config(text=punchlines[current_joke])

3. next_joke() this function basically calls tell_joke(), allowing the user to move on to another joke
def next_joke():
    tell_joke()

This exercise has some similarities with the previous exercise, specifically the structure of the main functions, although this exercise is data-driven, only needing to retrieve information and display it.


Student Manager is a program that manage and analyze the records of the students. It is used to keep track of their grades.

the core main functions are

1. view_one() this functions allows the user to interact with the stored student data, allows the user to search for a student.

def view_one():
    output_box.delete("1.0", END)
    search = search_entry.get().strip().lower()

    if search == "":
        output_box.insert(END, "Please type a student name or number first.")
        return

    found = False
    for i in range(len(student_names)):
        if search == student_numbers[i] or search in student_names[i].lower():
            output_box.insert(END, make_student_text(i))
            found = True

    if found == False:
        output_box.insert(END, "No student found.")

2. view_all this function displays every student's record in the output box.

def view_all():
    output_box.delete("1.0", END)
    total_percentage = 0

    for i in range(len(student_names)):
        output_box.insert(END, make_student_text(i))
        total_percentage = total_percentage + percentages[i]

    average = total_percentage / len(student_names)
    output_box.insert(END, "\nNumber of students: " + str(len(student_names)) + "\n")
    output_box.insert(END, "Average percentage: " + str(round(average, 1)) + "%\n")

This is the most challenging of the three, as this requires storing the information in it's proper separate lists and matching it through the view functions.

