import re,math
t=open('/home/redbeard/Work/SHRINCS/src-cache/ext-waystone-pr3-secp521r1/bip-schnorr-secp521r1.md').read()
n=int(re.search(r'curve order, \*0x([0-9A-F]+)\*',t).group(1),16)
p=int(re.search(r'field size, \*2<sup>521</sup> - 1\*, or \*0x([0-9A-F]+)\*',t).group(1),16)
print('p==2^521-1',p==2**521-1,'n bits',n.bit_length(),'2^256<n',2**256<n)
bad=2**521-n
print('2^521-n bits',bad.bit_length(),'log2 Pr[k>=n]',math.log2(bad)-521)
# message cap: x = t(66)||P(66)||m must be < 2^32
print('cap',2**32-132==2**32-(66+66))
# batch: randomizer range, count of values and zero probability
print('Pr[a_i=0] = 2^-128; BIP340 range 1..n-1 excludes 0')
# bound from footnote: scalars a_i*e_i bits
print('a_i*e_i bits <=',128+256)
