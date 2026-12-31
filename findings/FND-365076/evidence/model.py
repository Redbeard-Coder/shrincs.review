import re, sys
SUCC = set([80, 98] + list(range(126,130)) + list(range(131,135)) + [137,138,141,142] + list(range(149,154)) + list(range(187,255)))
print('OP_SUCCESSx opcode count in the BIP342 set (L57):', len(SUCC), '; 0xbb =', 0xbb, 'in set:', 0xbb in SUCC)

def decode(script, order):
    """order 'spec' = BIP342 L57-L62: scan left to right, first OP_SUCCESSx wins, a truncated push fails when reached.
       order 'pre' = a faulty variant that checks every push against the end of the script before honouring OP_SUCCESSx."""
    i = 0; success = False; trunc = False
    while i < len(script):
        op = script[i]; i += 1
        if op in SUCC:
            success = True
            if order == 'spec': return 'success'
            continue
        if 1 <= op <= 75: n = op
        elif op == 0x4c:
            if i >= len(script): trunc = True; break
            n = script[i]; i += 1
        elif op == 0x4d:
            if i + 2 > len(script): trunc = True; break
            n = int.from_bytes(script[i:i+2],'little'); i += 2
        elif op == 0x4e:
            if i + 4 > len(script): trunc = True; break
            n = int.from_bytes(script[i:i+4],'little'); i += 4
        else: n = 0
        if i + n > len(script): trunc = True; break
        i += n
    if trunc: return 'fail (truncated push)'
    if success: return 'success'
    return 'continue'

def verdict(script, stack_elems, big, order, limit_first=False):
    # spec order: decode (L57-62), then initial-stack limits (L63, 6,000 bytes / 1,000 elements in wayscript)
    d = decode(script, order)
    over = big > 6000 or stack_elems > 1000
    if limit_first and over: return 'fail (initial stack limit)'
    if d.startswith('fail'): return d
    if d == 'success': return 'success'
    return 'fail (initial stack limit)' if over else 'continue to execution'

# the question's leaf: <empty pubkey> OP_CHECKSIG OP_IF OP_SUCCESS187 <truncated push 0x4c with no length byte>
leaf = bytes([0x00, 0xac, 0x63, 0xbb, 0x4c])
ctl = bytes([0x00, 0xac, 0x63, 0x4c])   # control: same leaf without OP_SUCCESS187
print('leaf bytes:', leaf.hex(), ' control (no OP_SUCCESS):', ctl.hex())
print('%-46s %-26s %-26s %-30s' % ('case', 'BIP342 order (spec)', 'push-check-first variant', 'limits-before-decode variant'))
cases = [('leaf, 10,000-byte element, 1,500 elements', leaf, 1500, 10000),
         ('leaf, 520-byte element, 3 elements', leaf, 3, 520),
         ('control, 10,000-byte element, 1,500 elements', ctl, 1500, 10000),
         ('control, 520-byte element, 3 elements', ctl, 3, 520)]
res = {}
for name, s, n, b in cases:
    a = verdict(s, n, b, 'spec'); p = verdict(s, n, b, 'pre'); l = verdict(s, n, b, 'spec', limit_first=True)
    res[name] = (a, p, l)
    print('%-46s %-26s %-26s %-30s' % (name, a, p, l))
# any variant that disagrees with the spec on the leaf rows?
for name in list(res)[:2]:
    a, p, l = res[name]
    print(name, '-> push-first variant differs:', p != a, '; limits-first variant differs:', l != a)

# which of the eight required vector kinds (L306-313) mention OP_SUCCESS, an opcode in the set, a truncated push or the initial-stack cap?
lines = open(sys.argv[1]).read().split('\n')
s = next(i for i, l in enumerate(lines) if l.startswith('Test vectors must include'))
items = [(i + 1, l) for i, l in enumerate(lines[s + 1:], s + 1) if l.startswith('- ')]
print('required vector kinds:', len(items), 'at lines', items[0][0], '-', items[-1][0])
pat = re.compile(r'OP_SUCCESS|truncat|unparse|decode|initial stack|6,000|1,000|large element|opcode', re.I)
print('kinds mentioning OP_SUCCESS / truncated push / initial stack / opcode:', [n for n, t in items if pat.search(t)])
print('whole-file lines naming OP_SUCCESS:', [i+1 for i, l in enumerate(lines) if 'OP_SUCCESS' in l])
