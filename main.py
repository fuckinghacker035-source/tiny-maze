import os
i=os.listdir('/input')[0]
L=open('/input/'+i).read().split('\n')
f=open('/output/'+i[:-2]+'out','w')
p=1
for _ in[0]*int(L[0]):
 R,C=map(int,L[p].split());p+=1
 g='#'.join(L[p:p+R]);p+=R;w=C+1
 s=g.index('S');d={s:0};q=[s]
 for x in q:
  for j in x-1,x+1,x-w,x+w:
   if 0<=j<len(g)and g[j]!='#'and j not in d:d[j]=d[x]+1;q+=j,
 print(d.get(g.index('E'),-1),file=f)


