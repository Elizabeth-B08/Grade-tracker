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

    def calculate_gpa(average: int) -> float:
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


def apply_theme(theme):
    root.configure(bg=theme["bg"])

    style.configure(
        "TFrame",
        background=theme["bg"]
    )

    style.configure(
        "TLabel",
        background=theme["bg"],
        foreground=theme["fg"],
        font=("Segoe UI", 10)
    )

    style.configure(
        "TButton",
        font=("Segoe UI", 10, "bold"),
        padding=6
    )

    style.configure(
        "Accent.TButton",
        background=theme["accent"]
    )

    for widget in root.winfo_children():
        try:
            widget.configure(bg=theme["bg"])
        except:
            pass

root = tk.Tk()

root.title("Grade Tracker Pro")
root.geometry("1000x700")
root.minsize(900, 650)

style = ttk.Style()

DARK_THEME = {
    "bg": "#1e1e2e",
    "surface": "#313244",
    "accent": "#89b4fa",
    "text": "#ffffff",
    "success": "#22c55e",
    "warning": "#facc15",
    "danger": "#ef4444"
}

LIGHT_THEME = {
    "bg": "#f5f5f5",
    "surface": "#ffffff",
    "accent": "#2563eb",
    "text": "#222222",
    "success": "#16a34a",
    "warning": "#ca8a04",
    "danger": "#dc2626"
}

current_theme = DARK_THEME

def toggle_theme():
    global current_theme

    if current_theme == DARK_THEME:
        current_theme = LIGHT_THEME
    else:
        current_theme = DARK_THEME

    apply_theme(current_theme)

# -------------------------
# WINDOW SETUP
# -------------------------

root.title("Grade Tracker Pro")
root.geometry("1000x700")
root.minsize(900, 650)

style = ttk.Style()

DARK_THEME = {
    "bg": "#1e1e2e",
    "surface": "#313244",
    "accent": "#89b4fa",
    "text": "#ffffff",
    "success": "#22c55e",
    "warning": "#facc15",
    "danger": "#ef4444"
}

LIGHT_THEME = {
    "bg": "#f5f5f5",
    "surface": "#ffffff",
    "accent": "#2563eb",
    "text": "#222222",
    "success": "#16a34a",
    "warning": "#ca8a04",
    "danger": "#dc2626"
}

current_theme = DARK_THEME


def apply_theme(theme):
    root.configure(bg=theme["bg"])

    style.theme_use("clam")

    style.configure(
        "TFrame",
        background=theme["bg"]
    )

    style.configure(
        "TLabelframe",
        background=theme["bg"]
    )

    style.configure(
        "TLabelframe.Label",
        background=theme["bg"],
        foreground=theme["text"],
        font=("Segoe UI", 11, "bold")
    )

    style.configure(
        "TLabel",
        background=theme["bg"],
        foreground=theme["text"],
        font=("Segoe UI", 10)
    )

    style.configure(
        "TButton",
        font=("Segoe UI", 10, "bold"),
        padding=6
    )

    style.configure(
        "Treeview",
        rowheight=25
    )


def toggle_theme():
    global current_theme

    if current_theme == DARK_THEME:
        current_theme = LIGHT_THEME
    else:
        current_theme = DARK_THEME

    apply_theme(current_theme)


apply_theme(current_theme)

root.option_add("*Font", ("Segoe UI", 10))

# -------------------------
# HEADER
# -------------------------

header = tk.Frame(
    root,
    bg=current_theme["bg"]
)
header.pack(fill="x", pady=10)

title = tk.Label(
    header,
    text="📚 Grade Tracker Pro",
    font=("Segoe UI", 20, "bold"),
    bg=current_theme["bg"],
    fg=current_theme["accent"]
)
title.pack(side="left", padx=15)

ttk.Button(
    header,
    text="Toggle Theme",
    command=toggle_theme
).pack(side="right", padx=15)

# -------------------------
# NOTEBOOK TABS
# -------------------------

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

courses_tab = ttk.Frame(notebook)
assignments_tab = ttk.Frame(notebook)
analytics_tab = ttk.Frame(notebook)

notebook.add(courses_tab, text="Courses")
notebook.add(assignments_tab, text="Assignments")
notebook.add(analytics_tab, text="Analytics")

# -------------------------
# COURSE TAB
# -------------------------

course_frame = ttk.LabelFrame(
    courses_tab,
    text="Manage Courses"
)
course_frame.pack(
    fill="x",
    padx=10,
    pady=10
)

ttk.Label(
    course_frame,
    text="Course Name"
).grid(row=0, column=0, padx=5, pady=5)

course_name_entry = ttk.Entry(
    course_frame,
    width=30
)
course_name_entry.grid(row=0, column=1, padx=5)

ttk.Button(
    course_frame,
    text="Add Course",
    command=add_course
).grid(row=0, column=2, padx=5)

course_listbox = tk.Listbox(
    courses_tab,
    font=("Segoe UI", 10),
    height=10,
    bg="#313244",
    fg="white",
    selectbackground="#89b4fa",
    relief="flat"
)

course_listbox.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# -------------------------
# ASSIGNMENT TAB
# -------------------------

assignment_frame = ttk.LabelFrame(
    assignments_tab,
    text="Assignment Details"
)

assignment_frame.pack(
    fill="x",
    padx=10,
    pady=10
)

ttk.Label(
    assignment_frame,
    text="Assignment"
).grid(row=0, column=0, padx=5, pady=5)

assignment_name_entry = ttk.Entry(
    assignment_frame
)
assignment_name_entry.grid(row=0, column=1)

ttk.Label(
    assignment_frame,
    text="Mark"
).grid(row=1, column=0)

mark_entry = ttk.Entry(
    assignment_frame
)
mark_entry.grid(row=1, column=1)

ttk.Label(
    assignment_frame,
    text="Weight"
).grid(row=2, column=0)

weight_entry = ttk.Entry(
    assignment_frame
)
weight_entry.grid(row=2, column=1)

ttk.Label(
    assignment_frame,
    text="Due Date"
).grid(row=3, column=0)

due_date_entry = ttk.Entry(
    assignment_frame
)
due_date_entry.grid(row=3, column=1)

ttk.Button(
    assignment_frame,
    text="Add Assignment",
    command=add_assignment
).grid(
    row=4,
    column=0,
    columnspan=2,
    pady=10
)

assignment_listbox = tk.Listbox(
    assignments_tab,
    bg="#313244",
    fg="white",
    selectbackground="#89b4fa",
    relief="flat",
    font=("Segoe UI", 10)
)

assignment_listbox.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

button_frame = ttk.Frame(assignments_tab)
button_frame.pack(fill="x", padx=10)

ttk.Button(
    button_frame,
    text="Search",
    command=search_assignment
).pack(side="left", padx=3)

ttk.Button(
    button_frame,
    text="Sort Marks",
    command=sort_by_mark
).pack(side="left", padx=3)

ttk.Button(
    button_frame,
    text="Sort Due Date",
    command=sort_by_due_date
).pack(side="left", padx=3)

ttk.Button(
    button_frame,
    text="Delete",
    command=delete_selected
).pack(side="left", padx=3)

ttk.Button(
    button_frame,
    text="Update Mark",
    command=edit_assignment
).pack(side="left", padx=3)

search_entry = ttk.Entry(
    button_frame,
    width=20
)
search_entry.pack(side="right")

# -------------------------
# ANALYTICS TAB
# -------------------------

stats_frame = ttk.Frame(analytics_tab)
stats_frame.pack(fill="x", pady=10)

average_label = tk.Label(
    stats_frame,
    text="Average: 0% | GPA: 0.0",
    bg="#313244",
    fg="white",
    font=("Segoe UI", 12, "bold"),
    padx=15,
    pady=10
)

average_label.pack(
    fill="x",
    padx=10,
    pady=5
)

upcoming_label = tk.Label(
    stats_frame,
    text="Upcoming Assignments",
    bg="#313244",
    fg="white",
    justify="left",
    anchor="w",
    padx=15,
    pady=10
)

upcoming_label.pack(
    fill="x",
    padx=10,
    pady=5
)

status_label = tk.Label(
    analytics_tab,
    text="Ready",
    font=("Segoe UI", 10, "bold"),
    fg="#22c55e"
)

status_label.pack(pady=5)

analytics_buttons = ttk.Frame(analytics_tab)
analytics_buttons.pack(fill="x", pady=10)

ttk.Button(
    analytics_buttons,
    text="Save Grades",
    command=save_courses
).pack(side="left", padx=5)

ttk.Button(
    analytics_buttons,
    text="Upcoming",
    command=show_upcoming
).pack(side="left", padx=5)

ttk.Button(
    analytics_buttons,
    text="Show Graph",
    command=show_graph
).pack(side="left", padx=5)

graph_frame = ttk.Frame(
    analytics_tab
)

graph_frame.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# -------------------------
# EVENTS
# -------------------------

course_listbox.bind(
    "<<ListboxSelect>>",
    lambda e: refresh_assignments()
)

root.mainloop()

