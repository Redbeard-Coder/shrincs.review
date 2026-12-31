import re
import sys
src=open(sys.argv[1]).read().split('\n')
decl=re.compile(r'^(theorem|lemma|def|abbrev|private theorem|private lemma|instance)\s+([A-Za-z0-9_.\']+)')
starts=[]
for i,l in enumerate(src):
    m=decl.match(l)
    if m: starts.append((i,m.group(1),m.group(2)))
bodies={}
for k,(i,kind,name) in enumerate(starts):
    j=starts[k+1][0] if k+1<len(starts) else len(src)
    # stop at the Axioms section
    txt='\n'.join(src[i:j]); 
    bodies[name]=(kind,txt)
roots=[l.split('#print axioms ')[1].strip() for l in src if '#print axioms' in l]
names=set(bodies)
tok=re.compile(r"[A-Za-z_][A-Za-z0-9_.\']*")
reach=set(); stack=list(roots)
while stack:
    n=stack.pop()
    if n in reach or n not in bodies: continue
    reach.add(n)
    for t in set(tok.findall(bodies[n][1])):
        for cand in (t, t.split('.')[-1]):
            if cand in names and cand not in reach and cand!=n: stack.append(cand)
thm=[n for n,(k,_) in bodies.items() if k in('theorem','lemma','private theorem','private lemma')]
print('roots',len(roots),'theorems/lemmas',len(thm))
print('unreached theorems/lemmas:',[n for n in thm if n not in reach])
