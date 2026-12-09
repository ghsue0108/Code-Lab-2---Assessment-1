from tkinter import *

# open the file and read all the lines
file = open("Exercise 3 - Student Manager/studentMarks.txt", "r")
lines = file.readlines()
file.close()

# these lists hold the data, the same position in each list is the same student
student_names = []
student_numbers = []
coursework_totals = []
exam_marks = []
percentages = []
grades = []

# go through each line (starting at 1 because line 0 is the number of students)
for i in range(1, len(lines)):
    line = lines[i].strip()
    if line == "":
        continue

    parts = line.split(",")

    number = parts[0]
    name = parts[1]
    mark1 = int(parts[2])
    mark2 = int(parts[3])
    mark3 = int(parts[4])
    exam = int(parts[5])

    coursework_total = mark1 + mark2 + mark3
    percentage = (coursework_total + exam) / 160 * 100

    # work out the grade
    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    student_numbers.append(number)
    student_names.append(name)
    coursework_totals.append(coursework_total)
    exam_marks.append(exam)
    percentages.append(percentage)
    grades.append(grade)


# this makes the text for one student
def make_student_text(index):
    text = "Name: " + student_names[index] + "\n"
    text = text + "Student number: " + student_numbers[index] + "\n"
    text = text + "Coursework total: " + str(coursework_totals[index]) + "/60\n"
    text = text + "Exam mark: " + str(exam_marks[index]) + "/100\n"
    text = text + "Overall percentage: " + str(round(percentages[index], 1)) + "%\n"
    text = text + "Grade: " + grades[index] + "\n"
    text = text + "------------------------------\n"
    return text


# option 1
def view_all():
    output_box.delete("1.0", END)
    total_percentage = 0

    for i in range(len(student_names)):
        output_box.insert(END, make_student_text(i))
        total_percentage = total_percentage + percentages[i]

    average = total_percentage / len(student_names)
    output_box.insert(END, "\nNumber of students: " + str(len(student_names)) + "\n")
    output_box.insert(END, "Average percentage: " + str(round(average, 1)) + "%\n")


# option 2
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


# option 3
def view_highest():
    output_box.delete("1.0", END)  
    highest_index = 0

    for i in range(len(student_names)):
        total_i = coursework_totals[i] + exam_marks[i]
        total_highest = coursework_totals[highest_index] + exam_marks[highest_index]
        if total_i > total_highest:
            highest_index = i

    output_box.insert(END, "Student with the highest total score:\n\n")
    output_box.insert(END, make_student_text(highest_index))


# option 4
def view_lowest():
    output_box.delete("1.0", END)
    lowest_index = 0

    for i in range(len(student_names)):
        total_i = coursework_totals[i] + exam_marks[i]
        total_lowest = coursework_totals[lowest_index] + exam_marks[lowest_index]
        if total_i < total_lowest:
            lowest_index = i

    output_box.insert(END, "Student with the lowest total score:\n\n")
    output_box.insert(END, make_student_text(lowest_index))


# make the window
window = Tk()
window.title("Student Manager")
window.geometry("850x500")

# left side for the buttons
left_frame = Frame(window)
left_frame.pack(side=LEFT, padx=15, pady=15)

menu_label = Label(left_frame, text="MENU", font=("Arial", 16, "bold"))
menu_label.pack(pady=10)

button1 = Button(left_frame, text="1. View all student records", width=28, height=2,
                font=("Arial", 11), command=view_all)
button1.pack(pady=5)

search_label = Label(left_frame, text="Enter student name or number:", font=("Arial", 11))
search_label.pack(pady=(20, 0))

search_entry = Entry(left_frame, width=28, font=("Arial", 12))
search_entry.pack(pady=5)

button2 = Button(left_frame, text="2. View individual student record", width=28, height=2,
                font=("Arial", 11), command=view_one)
button2.pack(pady=5)

button3 = Button(left_frame, text="3. Show highest total score", width=28, height=2,
                font=("Arial", 11), command=view_highest)
button3.pack(pady=(20, 5))

button4 = Button(left_frame, text="4. Show lowest total score", width=28, height=2,
                font=("Arial", 11), command=view_lowest)
button4.pack(pady=5)

# right side for the output
right_frame = Frame(window)
right_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=10, pady=15)

scrollbar = Scrollbar(right_frame)
scrollbar.pack(side=RIGHT, fill=Y)

output_box = Text(right_frame, font=("Courier", 11), yscrollcommand=scrollbar.set)
output_box.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar.config(command=output_box.yview)

window.mainloop()
