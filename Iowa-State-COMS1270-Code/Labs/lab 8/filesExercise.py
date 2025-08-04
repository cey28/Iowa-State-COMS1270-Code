# filesExercise.py
# Author: Ceylin Telli
# Date: July 24, 2025
# COM S 127 - Section 1 - Lab #8
# Description: Combines students and scores data to produce grades.txt with total scores, sum, and average.

def read_students(filename):
    students = {}
    with open(filename, "r", encoding="utf-8") as f:
        next(f)  
        for line in f:
            line = line.strip()
            if not line:
                continue  
            parts = [x.strip() for x in line.split(",")]
            if len(parts) >= 2:
                student_id = parts[0]
                name = ", ".join(parts[1:]).strip()  
                students[student_id] = name
    return students

def read_scores(filename):
    scores = {}
    with open(filename, "r", encoding="utf-8") as f:
        next(f)  
        for line in f:
            line = line.strip()
            if not line:
                continue  
            parts = [x.strip() for x in line.split(",")]
            if len(parts) == 3:
                student_id, assignment, score = parts
                score = int(score)
                scores.setdefault(student_id, []).append(score)
    return scores

def calculate_grades(students, scores):
    grades = [["Student ID", "Name", "Total Scores", "Sum of All Scores", "Score Average"]]
    for student_id, name in students.items():
        student_scores = scores.get(student_id, [])
        total = len(student_scores)
        total_sum = sum(student_scores)
        average = round(total_sum / total, 1) if total > 0 else 0
        grades.append([student_id, name, str(total), str(total_sum), str(average)])
    return grades

def write_grades(filename, grades):
    with open(filename, "w", encoding="utf-8") as f:
        for row in grades:
            f.write(",".join(row))
            if row != grades[-1]:
                f.write("\n")
    print(f"Grades saved as: {filename}")

def main():
    students = read_students("students.txt")
    scores = read_scores("scores.txt")
    grades = calculate_grades(students, scores)
    write_grades("grades.txt", grades)

if __name__ == "__main__":
    main()
