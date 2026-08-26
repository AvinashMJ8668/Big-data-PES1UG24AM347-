import sys

current_dept = None
total_marks = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    department, marks = line.split("\t", 1)
    marks = float(marks)

    if current_dept == department:
        total_marks += marks
        count += 1
    else:
        if current_dept:
            print(f"{current_dept}\t{total_marks / count:.2f}")
        current_dept = department
        total_marks = marks
        count = 1

if current_dept:
    print(f"{current_dept}\t{total_marks / count:.2f}")