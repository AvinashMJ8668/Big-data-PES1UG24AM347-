import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("Student_ID"):
        continue
    parts = line.split(",")
    if len(parts) == 5:
        try:
            marks = float(parts[4].strip())
            status = "PASS" if marks >= 40 else "FAIL"
            print(f"{status}\t1")
        except ValueError:
            continue