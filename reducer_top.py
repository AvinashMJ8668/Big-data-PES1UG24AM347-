import sys
for line in sys.stdin:
 l=line.strip()
 if l:
  sid,r=l.split("\t",1)
  print(f"{sid},{r}")
