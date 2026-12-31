# Mutant header checks vs the public key headers present in test-vectors.csv (own scan of the file; nothing pinned is run)
import csv
d='/home/redbeard/Work/SHRINCS/src-cache/ext-waystone-pr3-secp521r1/bip-schnorr-secp521r1/'
rows=list(csv.DictReader(open(d+'test-vectors.csv')))
pkh=[int(r['public key'][:2],16) for r in rows if r['public key']]
sig=[int(r['signature'][:2],16) for r in rows if r['signature']]
hs=set(pkh)|{h&11 for h in sig}|{0,8,9,10,11}  # + headers of point-test-vectors.csv (00, 08-0B)
ref=lambda h: 8<=h<=11
muts={'h>12':lambda h:8<=h<=12,'h<7':lambda h:7<=h<=11,'7..12':lambda h:7<=h<=12,'h>14':lambda h:8<=h<=14,'h>15 (accept 0x0F)':lambda h:8<=h<=15}
for n,m in muts.items():
    diff=[hex(h) for h in sorted(hs) if m(h)!=ref(h)]
    print(n,'differs from the spec on headers present in the vectors:',diff or 'none -> passes every row')
print('headers 0x07, 0x0C-0x0E present:',[hex(h) for h in (7,12,13,14) if h in hs])
