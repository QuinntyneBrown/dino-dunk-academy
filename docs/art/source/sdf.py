import numpy as np, openvdb as vdb
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def L(x,y,z): return np.sqrt(x*x+y*y+z*z)
class G:
    def __init__(s,lo,hi,h):
        s.lo=np.array(lo,float); s.h=h; n=[int((b-a)/h)+1 for a,b in zip(lo,hi)]
        ax=[np.float32(a+np.arange(k)*h) for a,k in zip(lo,n)]; s.x,s.y,s.z=np.meshgrid(*ax,indexing='ij',sparse=True); s.n=n
    # plain Python numbers keep the grids in 32 bits: half the memory and time
    def ell(s,c,r,rx=0):
        c=[float(v) for v in c]; r=[float(v) for v in r]
        x=s.x-c[0];y=s.y-c[1];z=s.z-c[2]
        if rx: cs,sn=float(np.cos(rx)),float(np.sin(rx)); y,z=y*cs+z*sn,-y*sn+z*cs
        k0=L(x/r[0],y/r[1],z/r[2]); k1=L(x/r[0]**2,y/r[1]**2,z/r[2]**2); return k0*(k0-1)/np.maximum(k1,1e-6)
    def sph(s,c,r): c=[float(v) for v in c]; return L(s.x-c[0],s.y-c[1],s.z-c[2])-r
    def cap(s,a,b,r0,r1):
        a=np.array(a,float);b=np.array(b,float);d=b-a; q=float(d@d); a=a.tolist(); d=d.tolist(); r0=float(r0); r1=float(r1); t=np.clip(((s.x-a[0])*d[0]+(s.y-a[1])*d[1]+(s.z-a[2])*d[2])/q,0,1)
        return L(s.x-a[0]-t*d[0],s.y-a[1]-t*d[1],s.z-a[2]-t*d[2])-(r0+(r1-r0)*t)
    def path(s,P,R,k=.03):
        o=None
        for i in range(len(P)-1):
            q=s.cap(P[i],P[i+1],R[i],R[i+1]); o=q if o is None else smin(o,q,k)
        return o
    def mesh(s,d,name,mat,smooth=True,adapt=0.):
        import bpy
        g=vdb.FloatGrid(1.); g.copyFromArray(np.ascontiguousarray(np.broadcast_to(d,s.n)).astype(np.float32)/s.h); v,t,q=g.convertToPolygons(isovalue=0.,adaptivity=adapt)
        v=v*s.h+s.lo; m=bpy.data.meshes.new(name); m.from_pydata(v,[],[tuple(f[::-1]) for f in q.tolist()]+[tuple(f[::-1]) for f in t.tolist()]); m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool))
        o=bpy.data.objects.new(name,m); bpy.context.collection.objects.link(o)
        if mat: m.materials.append(mat)
        return o
    def at(s,d,p):
        q=(np.asarray(p)-s.lo)/s.h; i=np.clip(np.floor(q).astype(int),0,np.array(s.n)-2); f=q-i; o=0
        for a in (0,1):
            for b in (0,1):
                for c in (0,1): o=o+d[i[...,0]+a,i[...,1]+b,i[...,2]+c]*abs(1-a-f[...,0])*abs(1-b-f[...,1])*abs(1-c-f[...,2])
        return o
    def front(s,d,x,z,y0=-1.35,y1=0.2):
        ys=np.linspace(y0,y1,260); x=np.atleast_1d(x);z=np.atleast_1d(z)
        P=np.stack([np.repeat(x[:,None],260,1),np.repeat(ys[None],len(x),0),np.repeat(z[:,None],260,1)],-1); v=s.at(d,P)<0; return ys[np.argmax(v,1)]
