import re, sys
lines = open(sys.argv[1]).read().split('\n')
s = next(i for i, l in enumerate(lines) if l.startswith('Test vectors must include'))
items = [(i + 1, l) for i, l in enumerate(lines[s + 1:], s + 1) if l.startswith('- ')]
print('required vector kinds:', len(items), 'lines', items[0][0], '-', items[-1][0])
print('items that mention an empty signature:', [n for n, t in items if re.search(r'empty|no signature|zero-length', t, re.I)])
print('items that mention key_data length or an unknown-type check with an empty sig:', [n for n, t in items if re.search(r'key_data|empty sig', t, re.I)])
# step 1.1-1.5 model for an UNKNOWN key type t (outcome of OP_CHECKSIG): what the spec says versus a faulty variant
def spec(sig_empty):     return 'push empty (check fails)' if sig_empty else 'push 0x01 (success)'
def faulty(sig_empty):   return 'push 0x01 (success)'      # unknown type treated as always valid
rows = [(t, sig_empty) for t in (0x00, 0x04, 0x05, 0x80, 0xff, 0x45) for sig_empty in (False, True)]
agree = [(hex(t), se) for t, se in rows if spec(se) == faulty(se)]
differ = [(hex(t), se) for t, se in rows if spec(se) != faulty(se)]
print('rows where the faulty variant agrees with the spec:', len(agree), '(all non-empty sig)')
print('rows where it differs:', len(differ), '(all empty sig):', differ)
print('the L306 vector kind (success for undefined types) uses a non-empty sig, so the faulty variant passes it')
