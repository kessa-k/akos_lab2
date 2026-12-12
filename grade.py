def average_grade(grades):
    if len(grades) == 0:
        return 0
    total = 0
    for grade in grades:
        total = total + grade
    return total / len(grades)


print(average_grade([10, 10, 10]))