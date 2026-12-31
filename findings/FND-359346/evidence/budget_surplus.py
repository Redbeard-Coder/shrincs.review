# surplus = witness bytes of a signature element (CompactSize length + signature + hash type byte) minus its cost (bip-wayscript.md L124-126, L159-168)
def cs(n): return 1 if n<253 else 3 if n<65536 else 5
sz={0x01:64,0x02:131}; cost={0x01:50,0x02:131}
for t in (0x01,0x02,0x03,0x40,0x41,0x42,0x43):
    base=sum(sz.get(b,0) for b in (0x01,0x02) if t&b); cb=sum(cost.get(b,0) for b in (0x01,0x02) if t&b)
    if t&0x40: ranges={'S 0..20000':range(0,20001),'S 548..5800 (valid, element under 6000)':range(548,5801)}
    else: ranges={'no SHRINCS part':[0]}
    for name,rg in ranges.items():
        v=[]
        for S in rg:
            L=base+S+1; v.append(cs(L)+L-(cb+S))
        print(hex(t),name,'min surplus',min(v),'max',max(v))
