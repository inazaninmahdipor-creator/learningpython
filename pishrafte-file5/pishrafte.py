students = {
    "Ali": {
        "Math": 18,
        "Python": 20,
        "English": 16
    },
    "Sara": {
        "Math": 19,
        "Python": 18,
        "English": 20
    }
}

for name, lessons in students.items():
    total = 0

    for lesson, score in lessons.items():
        total += score

    average = total / len(lessons)

    print(name, "Average:", average)