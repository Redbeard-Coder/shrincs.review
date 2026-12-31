import re,sys
t=open('/src/bw.md').read()
blocks=re.findall(r'```python\n(.*?)```',t,re.S)
print('python blocks:',len(blocks))
code='\n'.join(blocks)
print('has import hashlib:', 'import hashlib' in t, ' ser_script def:', 'def ser_script' in t)
# 1) as written
g={}
exec(code,g)
leaf=(0xc2,bytes.fromhex('51'))
try: g['p2mr_output_script'](leaf)
except Exception as e: print('as written ->',type(e).__name__,e)
# 2) add only hashlib
import hashlib
g['hashlib']=hashlib
try: g['p2mr_output_script'](leaf)
except Exception as e: print('with hashlib only ->',type(e).__name__,e)
# 2b) ser_script only (no hashlib)
del g['hashlib']; g['ser_script']=lambda s: bytes([len(s)])+s
try: g['p2mr_output_script'](leaf)
except Exception as e: print('ser_script only ->',type(e).__name__,e)
g['hashlib']=hashlib
# 3) add ser_script (compactsize prefix)
def cs(n): return bytes([n]) if n<253 else b'\xfd'+n.to_bytes(2,'little') if n<65536 else b'\xfe'+n.to_bytes(4,'little')
g['ser_script']=lambda s: cs(len(s))+s
o=g['p2mr_output_script'](leaf); print('len',len(o),o[:2].hex())
tree=[[(0xc2,b'\x51'),(0xc2,b'\x52')],(0xc2,b'\x53')]
root=g['p2mr_output_script'](tree)[2:]
# round trip: rebuild root from witness
for i in range(3):
    w=g['p2mr_sign_script'](tree,i,[])
    script,cb=w[-2],w[-1]
    h=g['tagged_hash']('TapLeaf',bytes([cb[0]])+g['ser_script'](script))
    for k in range(1,len(cb)//32+1):
        s=cb[1+32*(k-1):1+32*k]
        a,b=(h,s) if h<s else (s,h)
        h=g['tagged_hash']('TapBranch',a+b)
    print(i,'roundtrip ok',h==root, 'cb len',len(cb))
