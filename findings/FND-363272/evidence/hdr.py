# model of the header rules of point_from_bytes / scalar_from_bytes_checked / sig_from_bytes as written at L148-190 (spec text)
pk_ok=lambda h: 8<=h<=11
sk_ok=lambda h: h in (16,20)
def sig_ok(h):
    if not 24<=h<=31: return False
    return pk_ok(h&11) and sk_ok(h&20)
pk=[h for h in range(256) if pk_ok(h)]; sk=[h for h in range(256) if sk_ok(h)]; sg=[h for h in range(256) if sig_ok(h)]
print('pk',pk,'sk',sk,'sig',sg)
# forbidden sets the question names
print('sk 0x11-0x13,0x15-0x17 rejected:',all(not sk_ok(h) for h in (0x11,0x12,0x13,0x15,0x16,0x17)))
print('pk 0x0C-0x0F rejected:',all(not pk_ok(h) for h in range(0x0c,0x10)))
# every accepted sig header splits into a pk header and an sk header and back (unique encoding)
print('sig bijection:',all((h&11)+(h&20)==h for h in sg), len(sg)==len(pk)*len(sk))
# which forbidden header bytes the CSV rows exercise
import csv
rows=list(csv.DictReader(open('/home/redbeard/Work/SHRINCS/src-cache/ext-waystone-pr3-secp521r1/bip-schnorr-secp521r1/test-vectors.csv')))
hs=lambda c:sorted({int(r[c][:2],16) for r in rows if r[c]})
print('sk headers in CSV',[hex(x) for x in hs('secret key')]); print('pk headers in CSV',[hex(x) for x in hs('public key')])
print('named sk forbidden not in CSV:',[hex(h) for h in (0x11,0x12,0x13,0x15,0x16,0x17) if h not in hs('secret key')])
print('named pk forbidden not in CSV:',[hex(h) for h in range(0x0c,0x10) if h not in hs('public key')])
