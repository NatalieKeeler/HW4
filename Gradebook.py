'''
Gradebook.py
Averages students' grades and gives them a letter grade
Ranks students by average grade
'''
students = {
 "Alice": [88, 92, 79],
 "Bob": [90, 85, 87],
 "Charlie": [70, 80, 75]
}

averages = {}
for student in students:
    average = sum(students[student])/len(students[student])

    if average >= 90:
        letter = "A"
    elif average >= 80:
        letter = "B"
    elif average >= 70:
        letter = "C"
    elif average >= 60:
        letter = "D"
    else:
        letter = "F"

    averages[student] = (average, letter)

averages_sorted = sorted(averages.items(), key=lambda x:x[1], reverse=True)
print(averages)
print(averages_sorted)

top_student = averages_sorted[0]
print(f"Top student: {top_student}")
