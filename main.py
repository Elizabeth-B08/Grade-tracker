import tkinter as tk
from tkinter import ttk, messagebox

from course import Course
from assignment import Assignment


courses = []


def add_course():
    name = course_name_entry.get()

    if name:
        course = Course(name)
        courses.append(course)

        course_listbox.insert(tk.END, name)
        course_name_entry.delete(0, tk.END)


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


root = tk.Tk()
root.title("Study Planner & Grade Tracker")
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
    text="Average: 0%"
)

average_label.pack()


course_listbox.bind(
    "<<ListboxSelect>>",
    lambda e: refresh_assignments()
)


root.mainloop()
