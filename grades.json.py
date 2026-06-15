import json


def save_courses(courses):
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


def search_assignment(course, keyword):
    results = []

    for assignment in course.assignments:
        if keyword.lower() in assignment.name.lower():
            results.append(assignment)

    return results


def sort_by_mark(course):
    course.assignments.sort(
        key=lambda x: x.mark,
        reverse=True
    )


def sort_by_due_date(course):
    course.assignments.sort(
        key=lambda x: x.due_date
    )


def delete_selected():
    selected = assignment_list.curselection()

    if selected:
        current_course.delete_assignment(selected[0])
        refresh_list()


def edit_assignment(index, new_mark):
    current_course.assignments[index].mark = new_mark