import os,json,urllib.request as u
# r2w1 centre bonus 4->5
# r2w2 advance bonus 7->8
R=[i//4+1 for i in range(32)]
F=[2*(i%4)+i//4%2 for i in range(32)]
N={chr(97+F[i])+str(R[i]):i for i in range(32)}
K=[5*(R[i] in(4,5)and 2<=F[i]<6)for i in range(32)]
B=[]
for i in range(32):
 q=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=R[i]+a,F[i]+b
  if 1<=x<9 and 0<=y<8 and(x+y)%2:q.append((a,b,(x-1)*4+y//2))
 B.append(q)
VA=[100+8*(R[i]-1)+K[i]for i in range(32)]
VB=[100+8*(8-R[i])+K[i]for i in range(32)]
KC=[178+K[i]for i in range(32)]
n=[0]
T={}
class O(Exception):pass
def P(p):
 a=b=c=d=0
 for i,ch in enumerate(p[:32]):
  if ch=='b':a|=1<<i
  elif ch=='B':b|=1<<i
  elif ch=='w':c|=1<<i
  elif ch=='W':d|=1<<i
 return a,b,c,d,p[33]=='w'
def J(s,k,o,p,e,f,q,g,v,t):
 d=0
 z=o|p|e|f
 for a,b,y in B[s]:
  if not k and a!=1-t*2:continue
  if(e|f)>>y&1:
   for c,h,l in B[y]:
    if(c,h)!=(a,b)or z>>l&1:continue
    d=1
    if not k and R[l]==(8 if t==0 else 1):v.append((g,l,q+(y,),1))
    else:J(l,k,o,p,e&~(1<<y),f&~(1<<y),q+(y,),g,v,t)
 if not d and q:v.append((g,s,q,0))
def G(A,B2,C,D,t):
 o,p,e,f=(A,B2,C,D)if t==0 else(C,D,A,B2)
 v=[]
 w=o|p
 while w:
  x=w&-w
  s=x.bit_length()-1
  w^=x
  J(s,p>>s&1,o&~x,p&~x,e,f,(),s,v,t)
 if v:return v
 w=o|p
 while w:
  x=w&-w
  s=x.bit_length()-1
  w^=x
  k=p>>s&1
  for a,b,y in B[s]:
   if not k and a!=1-t*2:continue
   if(o|p|e|f)>>y&1:continue
   v.append((s,y,(),(not k)and R[y]==(8 if t==0 else 1)))
 return v
def D(A,B2,C,D,t,m):
 s,e,q,r=m
 if t==0:o,p,E,F=A,B2,C,D
 else:o,p,E,F=C,D,A,B2
 x=1<<s
 k=p>>s&1
 o&=~x
 p&=~x
 for c in q:E&=~(1<<c);F&=~(1<<c)
 if k or r:p|=1<<e
 else:o|=1<<e
 return(o,p,E,F)if t==0 else(E,F,o,p)
def E(A,B2,C,D,t):
 s=100*(A.bit_count()-C.bit_count())+178*(B2.bit_count()-D.bit_count())
 for X,V,g in((A,VA,1),(C,VB,-1),(B2,KC,1),(D,KC,-1)):
  x=X
  while x:
   y=x&-x
   x^=y
   s+=g*V[y.bit_length()-1]
 return s if t==0 else -s
def Q(A,B2,C,H,t,a,b,q):
 n[0]+=1
 if n[0]>20000:raise O
 s=E(A,B2,C,H,t)
 if s>=b:return b
 if s>a:a=s
 if q<=0:return a
 v=[m for m in G(A,B2,C,H,t)if m[2]]
 for m in sorted(v,key=lambda m:(-len(m[2]),not m[3])):
  z=D(A,B2,C,H,t,m)
  s=-Q(z[0],z[1],z[2],z[3],1-t,-b,-a,q-1)
  if s>=b:return b
  if s>a:a=s
 return a
def S(A,B2,C,H,t,d,a,b,p):
 n[0]+=1
 if n[0]>20000:raise O
 k=(A,B2,C,H,t)
 e=T.get(k)
 if e and e[0]>=d:
  _,f,s=e
  if f==0:return s
  if f==1 and s>a:a=s
  elif f==2 and s<b:b=s
  if a>=b:return s
 v=G(A,B2,C,H,t)
 if not v:return -100000+p
 if d<=0:return Q(A,B2,C,H,t,a,b,12)
 w=-100000
 c=a
 for m in sorted(v,key=lambda m:(-len(m[2]),not m[3])):
  z=D(A,B2,C,H,t,m)
  s=-S(z[0],z[1],z[2],z[3],1-t,d-1,-b,-a,p+1)
  if s>w:w=s
  if s>a:a=s
  if a>=b:break
 if len(T)>300000:T.clear()
 T[k]=(d,2 if w<=c else 1 if w>=b else 0,w)
 return w
def Y(a,b,c,d,t,s):
 q=[N[s[i:i+2]]for i in range(0,len(s),2)]
 w=[]
 for x,y in zip(q,q[1:]):
  if abs(R[x]-R[y])==2:
   r=(R[x]+R[y])//2
   f=(F[x]+F[y])//2
   w.append((r-1)*4+f//2)
 return D(a,b,c,d,t,(q[0],q[-1],tuple(w),R[q[-1]]==(8 if t==0 else 1)))
def M(p,L):
 if len(L)==1:return L[0]
 a,b,c,d,t=P(p)
 n[0]=0
 w=L[0]
 o=list(L)
 for h in range(2,13):
  if n[0]>10000:break
  try:
   y=-100000
   u=None
   for s in o:
    z=Y(a,b,c,d,t,s)
    v=-S(z[0],z[1],z[2],z[3],1-t,h-1,-100000,100000,1)
    if v>y:y,u=v,s
   w=u
   o.remove(w)
   o.insert(0,w)
  except O:break
 return w
def H(x,o):
 q=u.Request(x,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q,timeout=9)as r:return json.loads(r.read())
def main():
 b=os.environ['MAKEFUN_ENV_URL']
 while 1:
  g=H(b+'/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   g=H(b+'/move',{'game':g['game'],'move':M(g['position'],g['legal_moves'])})
if __name__=='__main__':main()
