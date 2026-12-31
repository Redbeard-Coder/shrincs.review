import re, sys
lines = open(sys.argv[1]).read().split('\n')
s = next(i for i, l in enumerate(lines) if l.startswith('Test vectors must include'))
items = []
for i in range(s + 1, len(lines)):
    if lines[i].startswith('- '):
        items.append((i + 1, lines[i]))
    elif lines[i].startswith('## '):
        break
print('required vector kinds:', len(items), 'from line', items[0][0], 'to', items[-1][0])
pat = re.compile(r'leaf version|0xc2|0xc3|0xff|0xc0|undefined leaf', re.I)
for n, t in items:
    print(n, 'mentions a leaf version' if pat.search(t) else '-', '| annex' if 'annex' in t else '')
print('items about annexes that also mention a leaf version:', sum(1 for n, t in items if 'annex' in t and pat.search(t)))
