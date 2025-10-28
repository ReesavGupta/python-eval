students = [
    {"name": "Alice", "marks": [80, 75, 90]},
    {"name": "Bob", "marks": [70, 60, 65]},
    {"name": "Charlie", "marks": [95, 85, 100]},
    {"name": "David", "marks": [60, 70, 80]}
]

def grade_students(students):
    grade_dictionary = {"A": set(), "B": set(), "C": set()}
    for student in students:
        avg = sum(student["marks"]) / len(student["marks"])
        if avg >= 85:
            grade_dictionary["A"].add(student["name"])
        elif 70 <= avg < 85:
            grade_dictionary["B"].add(student["name"])
        else:
            grade_dictionary["C"].add(student["name"])

    return grade_dictionary

if __name__ == "__main__":
    result = grade_students(students)
    print(result)