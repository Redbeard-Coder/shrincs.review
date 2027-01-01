# Model of OP_CHECKSIG step order in bip-wayscript.md L150-200 (Step 1: empty pubkey fails; Step 2/3 only for non-empty sig;
# Step 5: empty sig pushes the empty vector). Only the decisions that matter here are modelled; verification itself is stubbed.
# Mutants: M1 = empty-signature early-out before the empty-pubkey check; M2 = the empty-pubkey check removed.
def spec(pubkey, sig):
    if len(pubkey) == 0: return "fail"                      # Step 1 (L155)
    if len(sig) == 0: return "push empty vector"            # Step 5 (L196-198): failed check, OP_CHECKSIG pushes empty vector
    t = pubkey[0]
    defined = t != 0 and (t & ~0x43) == 0 and (t & 0x43) == t   # defined key types use bits 0x01, 0x02, 0x40
    return "verify (defined type)" if defined else "push 0x01 (unknown type, verification skipped)"
def m1(pubkey, sig):
    if len(sig) == 0: return "push empty vector"
    return spec(pubkey, sig)
def m2(pubkey, sig):
    if len(pubkey) == 0: return spec(b"\x00", sig)          # treat like an unknown key type
    return spec(pubkey, sig)
pubkeys = {"empty": b"", "t=0x00": b"\x00", "t=0x01 + 32B": b"\x01" + bytes(32), "t=0x04 (unknown)": b"\x04" + bytes(5)}
sigs = {"empty": b"", "non-empty": b"\x01" * 65}
print("%-18s %-10s %-44s %-8s %-8s" % ("pubkey", "sig", "spec", "M1 same", "M2 same"))
diff = []
for pn, pk in pubkeys.items():
    for sn, sg in sigs.items():
        s, a, b = spec(pk, sg), m1(pk, sg), m2(pk, sg)
        print("%-18s %-10s %-44s %-8s %-8s" % (pn, sn, s, a == s, b == s))
        if a != s or b != s: diff.append((pn, sn))
print("inputs where a mutant differs from the spec:", diff)
print("all of them have an empty pubkey:", all(p == "empty" for p, _ in diff))
