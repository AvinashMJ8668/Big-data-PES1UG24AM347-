import sys
curr,total=None,0
for line in sys.stdin:
 l=line.strip()
 if not l: continue
 k,v=l.split("\t",1)
 if curr==k: total+=int(v)
 else:
  if curr: print(f"{curr}\t{total}")
  curr,total=k,int(v)
if curr: print(f"{curr}\t{total}")
