import csv,collections
d='/home/redbeard/Work/SHRINCS/src-cache/ext-waystone-pr3-secp521r1/bip-schnorr-secp521r1/'
rows=list(csv.DictReader(open(d+'test-vectors.csv')))
print(len(rows))
for col,L in (('secret key',66),('public key',66),('signature',131)):
    c=collections.Counter(); 
    for r in rows:
        v=r[col]
        if v: c[(len(v)//2, int(v[:2],16))]+=1
    print(col,sorted(c.items()))
# reject rows by header class
for r in rows:
    if r['verification result'].upper()=='FALSE' or r['verification result']=='':
        pk=r['public key'];sg=r['signature'];sk=r['secret key']
        print(r['index'],'sk',sk[:2],'pk',pk[:2],'sig',sg[:2],r['verification result'],r['comment'][:90])
pr=list(csv.DictReader(open(d+'point-test-vectors.csv')))
for r in pr: print('P',r['index'],r['encoded point'][:2],len(r['encoded point'])//2,r['comment'][:90])
