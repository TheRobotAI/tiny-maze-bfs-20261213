import os;f=os.listdir('/input')[0];a=open('/input/'+f).read().split()[1:];o=open('/output/'+f[:-2]+'out','w')
while a:
 R,W=map(int,a[:2]);W+=1;g='#'.join(a[2:R+2])+'#'*W;a=a[R+2:];e=g.find('E');v=q={g.find('S')};d=0
 while q and{e}-q:q={x+z for x in q for z in(1,-1,W,-W)if g[x+z]>'#'}-v;v|=q;d+=1
 print(d*(e in q)or-1,file=o)