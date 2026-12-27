import csv
import statistics

with open('scores.csv', 'r') as file:
    reader = csv.DictReader(file)
    
    students = []
    
    for row in reader:
        students.append({
            'name': row['name'],
            'score': int(row['score'])
        })
scores = [student['score'] for student in students]

mean_score = round(statistics.mean(scores), 2)
median_score = statistics.median(scores)

top_student = max(students, key=lambda student: student['score'])
bottom_student = min(students, key=lambda student: student['score'])

print(f"Mean score:", mean_score)
print(f"Median score:", median_score)
print(f"Top student:", top_student["name"])
print(f"Bottom student:", bottom_student["name"])
    