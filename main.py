import glob,json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
L=lambda s:[w.lower()for w in W(s)]
p=sorted(glob.glob('/input/*.in'))[0]
c=json.loads(open(p,'rb').read())
n,m,H,g=c['name'],c['mood'],c['history'],c['message']
S={w.lower()for w in W(g)if len(w)>2}
U=[h[6:]for h in H if h[5]==' ']
C=[h[11:]for h in H if h[5]!=' ']
B=[l for l in U if any(len(w)>2 and w.lower()in S for w in W(l))]
R=[]
[R.append(x)for l in B for x in N(l)if x not in R]
r=n+', '+M[m]+'!'
if R:r+=' '+' and '.join(R)
r+=' tell me more about it.'
if C and L(r)==L(C[-1]):r+=' again'
E=[]
[E.append(x)for x in N(g)if x not in E]
os.makedirs('/output',exist_ok=True)
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':E})+'\n')
