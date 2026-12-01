Code Documentation - Darick Morena CC5 Assessment 1

Exercise 1 - Math Quiz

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


