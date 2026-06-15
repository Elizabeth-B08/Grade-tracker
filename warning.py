from datetime import datetime

def upcoming_assignments(course):
    today = datetime.now()

    for assignment in course.assignments:
        due = datetime.strptime(
            assignment.due_date,
            "%Y-%m-%d"
        )

        days_left = (due - today).days

        if days_left <= 7:
            print(
                f"{assignment.name} due in "
                f"{days_left} day(s)"
            )