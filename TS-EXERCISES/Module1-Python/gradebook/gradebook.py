import csv
import statistics
import sys

def letter(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
    
def get_students(filename):
    students = []
    
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
                name = row['name'].strip()
                course = row['course'].strip()
                rawscore = (row['score'].strip())
                
                try:
                    score = int(rawscore)
                    
                    if score < 0 or score > 100:
                        raise ValueError
                    
                except ValueError:
                    print(f"Invalid score for student {name}: {rawscore}. Score must be an integer between 0 and 100.")
                    continue
                
                students.append({
                    'name': name,
                    'course': course,
                    'score': score,
                    'grade': letter(score)
                })
    return students

def calculate_statistics(students):
    scores = [student['score'] for student in students]
    
    print('Students:', len(students))
    
    if not scores:
        print("No valid scores available to calculate statistics.")
        return
    
    mean_score = round(statistics.mean(scores), 2)
    median_score = statistics.median(scores)
    
    highest = max(students, key=lambda student: student['score'])
    lowest = min(students, key=lambda student: student['score'])
    
    print(f"Mean score: {mean_score}")
    print(f"Median score: {median_score}")
    print(f"Highest score: {highest['score']} by {highest['name']}")
    print(f"Lowest score: {lowest['score']} by {lowest['name']}")
    
def report_students(students):
    sorted_students = sorted(
        students, key=lambda student: student['score'], reverse=True
    )
    
    with open('report.txt', 'w') as file:
        for student in sorted_students:
            file.write(
                f"{student['name']}, {student['course']}, {student['score']}, {student['grade']}\n"
            )
    print('Report saved successfully to report.txt')
    
    
def main():
    if len(sys.argv) == 1:
        sys.exit("Usage: python gradebook.py students.csv")
        
    if len(sys.argv) > 2:
        sys.exit("Too many arguments.")
    
    filename = sys.argv[1]
    
    if not filename.lower().endswith('.csv'):
        sys.exit("Invalid file format. Please provide a CSV file.")
    
    try:
        students = get_students(filename)
    except FileNotFoundError:
        sys.exit(f"File not found: {filename}")
    except (KeyError, csv.Error):
        sys.exit(f"Invalid CSV format in file: {filename}")
        
    calculate_statistics(students)
    report_students(students)
    
if __name__ == "__main__":
    main()
    