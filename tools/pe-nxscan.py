import sys,struct,os
def dc(p):
    try:
        with open(p,'rb') as f:
            h=f.read(4096)
            if h[:2]!=b'MZ':return None
            o=struct.unpack_from('<I',h,0x3c)[0]
            if o>4000 or h[o:o+4]!=b'PE\0\0':return None
            m=struct.unpack_from('<H',h,o+24)[0]
            return struct.unpack_from('<H',h,o+24+70)[0],m
    except Exception:return None
tot=bad=0
for r in sys.argv[1:]:
    for d,_,fs in os.walk(r):
        for n in fs:
            if n.lower().endswith(('.exe','.dll')):
                p=os.path.join(d,n)
                if os.path.islink(p):continue
                x=dc(p)
                if x is None:continue
                tot+=1
                if not x[0]&0x100:
                    bad+=1;print('NO_NX',hex(x[0]),'pe32' if x[1]==0x10b else 'pe32+',p)
print('total',tot,'noNX',bad)
