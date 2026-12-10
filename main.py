import os
from bisect import*
f=os.listdir('/input')[0]
g=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-3]+'.out','w')
for _ in[0]*next(g):
 d=[]
 for _ in[0]*next(g):
  j=bisect_left(d,x:=next(g));d[j:j+1]=x,
 print(len(d),file=w)
