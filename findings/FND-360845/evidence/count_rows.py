import csv
for f in ('test-vectors.csv','point-test-vectors.csv'):
    rows=list(csv.reader(open('/src/bip-schnorr-secp521r1/'+f)))[1:]
    print(f, len(rows), 'rows')
    if f=='test-vectors.csv':
        from collections import Counter
        c=Counter((len(r[1])//2,len(r[2])//2,len(r[6])//2,r[7]) for r in rows)
        print('(seckey,pubkey,sig bytes,result): count', dict(c))
    else:
        print('point lengths', sorted({len(r[1])//2 for r in rows}))
