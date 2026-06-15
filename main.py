import tkinter as tk
from tkinter import ttk, messagebox

from course import Course
from assignment import Assignment
import json
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

courses = []


def add_course():
    name = course_name_entry.get()

    if name:
        course = Course(name)
        courses.append(course)

        course_listbox.insert(tk.END, name)
        course_name_entry.delete(0, tk.END)

class Assignment:
    def __init__(self, name, mark, weight, due_date):
        self.name = name
        self.mark = mark
        self.weight = weight
        self.due_date = due_date
def add_assignment():
    selection = course_listbox.curselection()

    if not selection:
        messagebox.showerror(
            "Error",
            "Select a course first."
        )
        return

    course = courses[selection[0]]

    try:
        assignment = Assignment(
            assignment_name_entry.get(),
            float(mark_entry.get()),
            float(weight_entry.get()),
            due_date_entry.get()
        )

        course.add_assignment(assignment)

        refresh_assignments()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter valid values."
        )


def refresh_assignments():
    assignment_listbox.delete(0, tk.END)

    selection = course_listbox.curselection()

    if not selection:
        return

    course = courses[selection[0]]

    for assignment in course.assignments:
        assignment_listbox.insert(
            tk.END,
            f"{assignment.name} | "
            f"{assignment.mark}% | "
            f"Weight: {assignment.weight}"
        )

    avg = course.calculate_average()

    average_label.config(
        text=f"Average: {avg}%"
    )

class Course:
    def __init__(self, name):
        self.name = name
        self.assignments = []

    def add_assignment(self, assignment):
        self.assignments.append(assignment)

    def delete_assignment(self, index):
        if 0 <= index < len(self.assignments):
            self.assignments.pop(index)

    def calculate_average(self):
        if not self.assignments:
            return 0

        weighted_total = 0
        total_weight = 0

        for a in self.assignments:
            weighted_total += a.mark * a.weight
            total_weight += a.weight

        return round(weighted_total / total_weight, 2)

    def calculate_gpa(average):
        if average >= 90:
            return 4.0
        elif average >= 85:
            return 3.9
        elif average >= 80:
            return 3.7
        elif average >= 77:
            return 3.3
        elif average >= 73:
            return 3.0
        elif average >= 70:
            return 2.7
        elif average >= 67:
            return 2.3
        elif average >= 63:
            return 2.0
        elif average >= 60:
            return 1.7
        else:
            return 0.0
def save_courses():
    data = {}

    for course in courses:
        data[course.name] = []

        for assignment in course.assignments:
            data[course.name].append({
                "name": assignment.name,
                "mark": assignment.mark,
                "weight": assignment.weight,
                "due_date": assignment.due_date
            })

    with open("grades.json", "w") as f:
        json.dump(data, f, indent=4)


    status_label.config(
        text="Grades saved successfully!"


    )

def search_assignment():
    keyword = search_entry.get().lower()

    assignment_listbox.delete(0, tk.END)

    selection = course_listbox.curselection()

    if not selection:
        return

    course = courses[selection[0]]

    for assignment in course.assignments:
        if keyword in assignment.name.lower():
            assignment_listbox.insert(
                tk.END,
                f"{assignment.name} | "
                f"{assignment.mark}%"
            )

            refresh_assignments()

def sort_by_mark():
    selection = course_listbox.curselection()

    if not selection:
        return

    course = courses[selection[0]]

    course.assignments.sort(
        key=lambda x: x.mark,
        reverse=True
    )

    avg = course.calculate_average()
    gpa = Course.calculate_gpa(avg)

    average_label.config(
        text=f"Average: {avg}% | GPA: {gpa}"


    )

    refresh_assignments()

def sort_by_due_date():
    selection = course_listbox.curselection()

    if not selection:
        return

    course = courses[selection[0]]

    course.assignments.sort(
        key=lambda x: x.due_date
    )

    avg = course.calculate_average()
    gpa = Course.calculate_gpa(avg)

    average_label.config(
        text=f"Average: {avg}% | GPA: {gpa}"
    )

def delete_selected():
    course_selection = course_listbox.curselection()
    assignment_selection = assignment_listbox.curselection()

    if not course_selection:
        messagebox.showerror(
            "Error",
            "Select a course first."
        )
        return

    if not assignment_selection:
        messagebox.showerror(
            "Error",
            "Select an assignment to delete."
        )
        return

    course = courses[course_selection[0]]

    if messagebox.askyesno(
        "Delete Assignment",
        "Are you sure you want to delete this assignment?"
    ):
        course.delete_assignment(
            assignment_selection[0]
        )

        refresh_assignments()  # updates listbox

        avg = course.calculate_average()
        gpa = Course.calculate_gpa(avg)

        average_label.config(
            text=f"Average: {avg}% | GPA: {gpa}"
        )
def edit_assignment():
    course_selection = course_listbox.curselection()
    assignment_selection = assignment_listbox.curselection()

    if not course_selection or not assignment_selection:
        return

    try:
        new_mark = float(mark_entry.get())

        course = courses[course_selection[0]]

        course.assignments[
            assignment_selection[0]
        ].mark = new_mark

        avg = course.calculate_average()
        gpa = Course.calculate_gpa(avg)

        average_label.config(
            text=f"Average: {avg}% | GPA: {gpa}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a valid mark."
        )

def show_upcoming():
    selection = course_listbox.curselection()

    if not selection:
        return

    course = courses[selection[0]]

    today = datetime.now()

    text = ""

    for assignment in course.assignments:

        due = datetime.strptime(
            assignment.due_date,
            "%Y-%m-%d"
        )

        days_left = (due - today).days

        if days_left <= 7:
            text += (
                f"{assignment.name}: "
                f"{days_left} day(s)\n"
            )

    if not text:
        text = "No assignments due soon."

    upcoming_label.config(text=text)


def show_graph():

    selection = course_listbox.curselection()

    if not selection:
        return

    course = courses[selection[0]]

    for widget in graph_frame.winfo_children():
        widget.destroy()

    names = [a.name for a in course.assignments]
    marks = [a.mark for a in course.assignments]

    fig, ax = plt.subplots(figsize=(6, 3))

    ax.bar(names, marks)

    ax.set_title(course.name)
    ax.set_ylabel("Mark (%)")
    ax.set_ylim(0, 100)

    canvas = FigureCanvasTkAgg(
        fig,
        master=graph_frame
    )

    canvas.draw()
    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )

root = tk.Tk()
root.title("Grade Tracker")
root.geometry("800x600")


# COURSE SECTION

tk.Label(root, text="Course Name").pack()

course_name_entry = tk.Entry(root)
course_name_entry.pack()

tk.Button(
    root,
    text="Add Course",
    command=add_course
).pack()

course_listbox = tk.Listbox(root)
course_listbox.pack(fill="x")


# ASSIGNMENT SECTION

tk.Label(root, text="Assignment").pack()

assignment_name_entry = tk.Entry(root)
assignment_name_entry.pack()

tk.Label(root, text="Mark").pack()

mark_entry = tk.Entry(root)
mark_entry.pack()

tk.Label(root, text="Weight").pack()

weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Due Date (YYYY-MM-DD)").pack()

due_date_entry = tk.Entry(root)
due_date_entry.pack()

tk.Button(
    root,
    text="Add Assignment",
    command=add_assignment
).pack()


assignment_listbox = tk.Listbox(root)
assignment_listbox.pack(
    fill="both",
    expand=True
)

average_label = tk.Label(
    root,
    text="Average: 0% | GPA: 0.0"
)

average_label.pack()

upcoming_label = tk.Label(
    root,
    text="Upcoming Assignments",
    justify="left"
)
upcoming_label.pack()

status_label = tk.Label(
    root,
    text="Ready",
    fg="blue"
)
status_label.pack()

course_listbox.bind(
    "<<ListboxSelect>>",
    lambda e: refresh_assignments()
)

tk.Button(
    root,
    text="Save Grades",
    command=save_courses
).pack()

search_entry = tk.Entry(root)
search_entry.pack()

tk.Button(
    root,
    text="Search Assignment",
    command=search_assignment
).pack()

tk.Button(
    root,
    text="Sort By Mark",
    command=sort_by_mark
).pack()

tk.Button(
    root,
    text="Sort By Due Date",
    command=sort_by_due_date
).pack()

tk.Button(
    root,
    text="Delete Assignment",
    command=delete_selected
).pack()

tk.Button(
    root,
    text="Update Mark",
    command=edit_assignment
).pack()

tk.Button(
    root,
    text="Upcoming Assignments",
    command=show_upcoming
).pack()

tk.Button(
    root,
    text="Show Graph",
    command=show_graph
).pack()

graph_frame = tk.Frame(root)
graph_frame.pack(fill="both", expand=True)

root.mainloop()
