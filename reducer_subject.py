import sys
curr,total,cnt=None,0.0,0
for line in sys.stdin:
 l=line.strip()
 if not l: continue
 k,v=l.split("\t",1)
 v=float(v)
 if curr==k: total+=v; cnt+=1
 else:
  if curr: print(f"{curr}\t{total/cnt:.2f}")
  curr,total,cnt=k,v,1
if curr: print(f"{curr}\t{total/cnt:.2f}")
