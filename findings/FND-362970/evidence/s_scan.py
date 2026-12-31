# Own affine P-521 arithmetic (not the pinned reference): k*G for k = 0, n, n-1, 1; and s = 0 in the vectors.
import csv, sys, re
T=open(sys.argv[2]).read()
def K(name): return int(re.search(r'\*'+name+r'\* refers to the [a-z ]+,? \*(0x[0-9A-F]+)\*',T).group(1),16)
p=2**521-1
n=K('n')
b=K('b')
print('n bits',n.bit_length(),'b from spec')
G=(0x00C6858E06B70404E9CD9E3ECB662395B4429C648139053FB521F828AF606B4D3DBAA14B5E77EFE75928FE1DC127A2FFA8DE3348B3C1856A429BF97E7E31C2E5BD66,
   0x011839296A789A3BC0045C8A5FB42C7D1BD998F54449579B446817AFBD17273E662C97EE72995EF42640C550B9013FAD0761353C7086A272C24088BE94769FD16650)
O=None
def add(P,Q):
    if P is O: return Q
    if Q is O: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return O
    if P==Q: l=(3*P[0]*P[0]-3)*pow(2*P[1],-1,p)%p
    else: l=(Q[1]-P[1])*pow(Q[0]-P[0],-1,p)%p
    x=(l*l-P[0]-Q[0])%p; return (x,(l*(P[0]-x)-P[1])%p)
def mul(k,P):   # left-to-right double-and-add over bit_length(k); k = 0 runs no iterations
    R=O
    for i in reversed(range(k.bit_length())):
        R=add(R,R)
        if (k>>i)&1: R=add(R,P)
    return R
assert (G[1]**2-(G[0]**3-3*G[0]+b))%p==0
print("0*G is O:",mul(0,G) is O)
print("1*G == G:",mul(1,G)==G)
print("n*G is O:",mul(n,G) is O)
print("(n-1)*G == (x(G), p-y(G)):",mul(n-1,G)==(G[0],p-G[1]))
print("(n-1)*G + G is O:",add(mul(n-1,G),G) is O)
# s = 0 and s >= n in the signature vectors (header bits 2 and 4 of sig[0] give the top scalar bit, as sig_from_bytes says)
rows=list(csv.DictReader(open(sys.argv[1])))
z=[];big=[]
for r in rows:
    sg=r["signature"]
    if len(sg)!=262: continue
    sb=bytes.fromhex(sg); h=sb[0]&20
    if h not in (16,20): continue
    s=2**520*((h-16)//4)+int.from_bytes(sb[66:131],'big')
    if s==0: z.append((r["index"],r["verification result"],r["comment"][:60]))
    if s>=n: big.append(r["index"])
print("vectors",len(rows),"with s = 0:",z,"with s >= n:",big)
