import os
f=os.listdir('/input')[0]
a=open('/input/'+f).read().split()
o=open('/output/'+f[:-2]+'out','w')
i=1
for _ in[0]*int(a[0]):
 R,C=map(int,a[i:i+2]);i+=2;W=C+1;p='#'*W
 g=p+'#'.join(a[i:i+R])+p;i+=R
 s=g.find('S');e=g.find('E');v=q={s};d=0
 while q and e not in q:
  q={x+z for x in q for z in(1,-1,W,-W)if g[x+z]>'#'}-v;v|=q;d+=1
 print(d*(e in q)or-1,file=o)
