import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("Student_ID"):
        continue
    parts = line.split(",")
    if len(parts) == 5:
        try:
            department = parts[1].strip()
            marks = float(parts[4].strip())
            print(f"{department}\t{marks}")
        except ValueError:
            continue