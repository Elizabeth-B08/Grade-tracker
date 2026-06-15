import matplotlib.pyplot as plt

def show_graph(course):
    names = [a.name for a in course.assignments]
    marks = [a.mark for a in course.assignments]

    plt.figure(figsize=(8,4))
    plt.bar(names, marks)

    plt.title(course.name)
    plt.ylabel("Mark (%)")
    plt.ylim(0,100)

    plt.show()