import sys
for line in sys.stdin:
 l=line.strip()
 if not l or l.startswith("Student_ID"): continue
 p=l.split(",")
 if len(p)==5:
  try:
   if float(p[4].strip())>=85: print(f"{p[0].strip()}\t{p[1].strip()},{p[3].strip()},{p[4].strip()}")
  except: pass
