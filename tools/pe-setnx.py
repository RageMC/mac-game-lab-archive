import sys,struct,shutil
src,dst=sys.argv[1:3]; shutil.copyfile(src,dst)
with open(dst,'r+b') as f:
    h=f.read(1024); o=struct.unpack_from('<I',h,0x3c)[0]; p=o+24+70
    f.seek(p); v=struct.unpack('<H',f.read(2))[0]; f.seek(p); f.write(struct.pack('<H',v|0x100))
