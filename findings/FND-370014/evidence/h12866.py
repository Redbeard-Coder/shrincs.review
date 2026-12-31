# Own harness (runner k, lease 12866): x = 0 public key vs verification vectors.
import csv, sys
sys.path.insert(0, '/src')
import reference as ref

def verify_inf_mutant(msg, pk, sig):
    """Like ref.schnorr_verify, but decodes a public key with X = 0 as the point at infinity."""
    assert len(pk) == 66 and len(sig) == 131
    u = 2**520 * (pk[0] % 2) + int.from_bytes(pk[1:], 'big')
    if 8 <= pk[0] <= 11 and u == 0:
        P = None  # infinity
    else:
        P = ref.point_from_bytes(pk)
        if P is None:
            return False
    R_s = ref.sig_from_bytes(sig)
    if R_s is None:
        return False
    (R, s) = R_s
    e = ref.int_from_bytes(ref.tagged_hash("secp521r1-schnorr/challenge", ref.point_to_bytes(R) + pk + msg))
    return ref.point_mul(ref.G, s) == ref.point_add(R, ref.point_mul(P, e))

def verify_reject_mutant(msg, pk, sig):
    """Like ref.schnorr_verify, but rejects the encoding of a public key with X = 0."""
    u = 2**520 * (pk[0] % 2) + int.from_bytes(pk[1:], 'big')
    if u == 0:
        return False
    return ref.schnorr_verify(msg, pk, sig)

rows = list(csv.DictReader(open('/src/test-vectors.csv')))
for name, f in [('reference', ref.schnorr_verify), ('inf_mutant', verify_inf_mutant), ('reject_mutant', verify_reject_mutant)]:
    ok = bad = 0
    for r in rows:
        if not r['public key']:
            continue
        exp = r['verification result'] == 'TRUE'
        got = f(bytes.fromhex(r['message']), bytes.fromhex(r['public key']), bytes.fromhex(r['signature']))
        if got == exp: ok += 1
        else: bad += 1; print('  mismatch', name, r['index'], r['comment'])
    print(name, 'verification rows matching expected:', ok, 'mismatching:', bad)

x0 = [r for r in rows if r['public key'] and int.from_bytes(bytes.fromhex(r['public key'])[1:], 'big') == 0 and bytes.fromhex(r['public key'])[0] in (8, 10)]
print('rows with an X = 0 public key:', len(x0))

# Candidate vector: public key = X-zero point, R = s*G, so s*G = R + e*infinity.
for hdr in (8, 10):
    pk = bytes([hdr]) + bytes(65)
    assert ref.point_from_bytes(pk) is not None and ref.point_from_bytes(pk)[0] == 0
    s = 1
    sig = ref.sig_to_bytes(ref.point_mul(ref.G, s), s)
    msg = bytes(32)
    print('pk header 0x%02x: reference=%s inf_mutant=%s reject_mutant=%s sig=%s' % (hdr, ref.schnorr_verify(msg, pk, sig), verify_inf_mutant(msg, pk, sig), verify_reject_mutant(msg, pk, sig), sig.hex()[:20] + '...'))

# Point vectors on the two decoders' X = 0 rows
prow = list(csv.DictReader(open('/src/point-test-vectors.csv')))
for r in prow[:2]:
    P = ref.point_from_bytes(bytes.fromhex(r['encoded point']))
    print('point row', r['index'], r['comment'], 'reference decodes to X=0:', P is not None and P[0] == 0)
