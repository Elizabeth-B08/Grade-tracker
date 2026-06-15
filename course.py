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