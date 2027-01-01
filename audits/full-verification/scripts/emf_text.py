"""Read positioned text out of an EMF picture (Excel tables pasted into Word as pictures)."""
import struct,sys,collections
def texts(path):
    b=open(path,'rb').read();o=0;out=[];wx=wy=0;sx=sy=1;org=(0,0);T=(1,0,0,1,0,0);types=collections.Counter()
    while o<len(b):
        t,s=struct.unpack_from('<II',b,o)
        if s<8: break
        types[t]+=1
        if t==35: T=struct.unpack_from('<6f',b,o+8)
        if t==36:
            M=struct.unpack_from('<6f',b,o+8);mode=struct.unpack_from('<I',b,o+32)[0]
            if mode==1: T=(1,0,0,1,0,0)
            elif mode==4: T=M
            else:
                a=M if mode==2 else T;c=T if mode==2 else M
                T=(a[0]*c[0]+a[1]*c[2],a[0]*c[1]+a[1]*c[3],a[2]*c[0]+a[3]*c[2],a[2]*c[1]+a[3]*c[3],a[4]*c[0]+a[5]*c[2]+c[4],a[4]*c[1]+a[5]*c[3]+c[5])
        if t in(84,83):
            l,tp,r,bt=struct.unpack_from('<4i',b,o+8);x,y,n,off=struct.unpack_from('<iiII',b,o+36)
            s_=b[o+off:o+off+n*(2 if t==84 else 1)].decode('utf-16le' if t==84 else 'latin1','replace')
            if s_.strip(): out.append((round(T[0]*x+T[2]*y+T[4],1),round(T[1]*x+T[3]*y+T[5],1),s_.strip(),(l,tp,r,bt)))
        o+=s
    return out,types
if __name__=='__main__':
    o,t=texts(sys.argv[1]);print(len(o),t.most_common(12))
    for x in o[:int(sys.argv[2])]: print(x)
