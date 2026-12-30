import itertools,sys,json
v=int(sys.argv[1]); kind=sys.argv[2]; K=int(sys.argv[3]); out=sys.argv[4]
perms=[]
if kind.startswith('rot'):
    step=int(kind[3:]); s=0
    while True:
        perms.append([(i+s)%v for i in range(v)]); s=(s+step)%v
        if s==0: break
elif kind=='refl':
    perms=[list(range(v)),[(-i)%v for i in range(v)]]
print('group',len(perms),flush=True)
edges=list(itertools.combinations(range(v),5)); seen=set(); orbits=[]
for e in edges:
    if e in seen: continue
    orb=sorted({tuple(sorted(p[i] for i in e)) for p in perms})
    for f in orb: seen.add(f)
    orbits.append(orb)
print('orbits',len(orbits),'sizes',sorted({len(o) for o in orbits}),flush=True)
def canon(mask):
    return min(sum(1<<p[i] for i in range(v) if mask>>i&1) for p in perms)
reps={canon(m) for m in range(1,(1<<v)-1)}
print('reps',len(reps),flush=True)
clauses=[]
emasks=[[sum(1<<j for j in e) for e in orb] for orb in orbits]
for mask in reps:
    clauses.append([i+1 for i,orb in enumerate(emasks) if any(m&mask in (0,m) for m in orb)])
E=len(orbits)
# weighted sequential counter: s[i][j] (i=0..E-1 processed count i+1, j=0..K) forced if sum_{<=i} > j
def S(i,j): return E+1+i*(K+1)+j
for i,orb in enumerate(orbits):
    w=len(orb); x=i+1
    for j in range(K+1):
        if i>0: clauses.append([-S(i-1,j),S(i,j)])
        if j<w: clauses.append([-x,S(i,j)])
        elif i>0: clauses.append([-x,-S(i-1,j-w),S(i,j)])
        # i==0 and j>=w: no clause (sum=w<=j)
clauses.append([-S(E-1,K)])
nvars=E+E*(K+1)
with open(out,'w') as f:
    f.write(f"p cnf {nvars} {len(clauses)}\n")
    for c in clauses: f.write(" ".join(map(str,c))+" 0\n")
json.dump(orbits,open(out+'.orbits.json','w'))
print('cnf vars',nvars,'clauses',len(clauses))
