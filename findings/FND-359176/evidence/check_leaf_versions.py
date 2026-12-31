import re,hashlib
t=open('/src/bw.md').read()
code='\n'.join(re.findall(r'```python\n(.*?)```',t,re.S))
g={'hashlib':hashlib,'ser_script':lambda s: bytes([len(s)])+s}
exec(code,g)
sc=b'\x51'
print('docstring:',[l.strip() for l in g['p2mr_output_script'].__doc__.splitlines() if 'must' in l])
for v in (0x00,0x50,0x51,0xba,0xbf,0xc0,0xc1,0xc2,0xff):
    o=g['p2mr_output_script']((v,sc)); w=g['p2mr_sign_script']((v,sc),0,[]) 
    print(hex(v),'output ok len',len(o),'control block first byte',hex(w[-1][0]))
for v in (0x100,-1):
    try: g['p2mr_output_script']((v,sc))
    except Exception as e: print(hex(v),type(e).__name__)
