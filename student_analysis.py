
students = {
    "Arun": 85,
    "Priya": 92,
    "Kumar": 76,
    "Divya": 89,
    "Ravi": 68
}

average = sum(students.values()) / len(students)

print("Student Marks Analysis")
print("----------------------")

for name, mark in students.items():
    print(name, ":", mark)

print("Average Marks:", average)
print("Highest Mark:", max(students.values()))
print("Lowest Mark:", min(students.values()))
