# Runs the pinned reference.py (read-only at /src) on out-of-contract lengths.
import sys, importlib.util
spec = importlib.util.spec_from_file_location("ref", "/src/bip-schnorr-secp521r1/reference.py")
ref = importlib.util.module_from_spec(spec); spec.loader.exec_module(ref)
msg = bytes(32)
# 66-byte pk with header 0x08 and a small x that is not on the curve (searched below): point_from_bytes returns None
for xv in range(1, 50):
    bad_pk = bytes([8]) + bytes(64) + bytes([xv])
    if ref.point_from_bytes(bad_pk) is None:
        break
assert ref.point_from_bytes(bad_pk) is None
def run(label, pk, sig):
    try:
        print(label, '->', ref.schnorr_verify(msg, pk, sig))
    except Exception as e:
        print(label, '-> raises', type(e).__name__, str(e))
sig131 = bytes([24]) + bytes(130)
run('off-curve pk (66), sig 131', bad_pk, sig131)
run('off-curve pk (66), sig 130', bad_pk, bytes(130))
run('off-curve pk (66), sig 132', bad_pk, bytes(132))
run('pk 65, sig 131', bad_pk[:65], sig131)
run('pk 67, sig 131', bad_pk + b'\0', sig131)
run('pk 65, sig 130', bad_pk[:65], bytes(130))
