def calculate_average(marks):
    return sum(marks) / len(marks)
students = {
    "John": [85, 78, 92],
    "Alice": [88, 79, 95],
    "Bob": [70, 75, 80]
}
average_marks = {}
top_student = ""
highest_average = 0
for name, marks in students.items():
    avg = calculate_average(marks)
    average_marks[name] = round(avg, 2)

    if avg > highest_average:
        highest_average = avg
        top_student = name
print("Average Marks:", average_marks)
print("Top Performer:", top_student)
