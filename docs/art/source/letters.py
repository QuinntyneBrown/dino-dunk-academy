# The letters of the wordmark, drawn from arcs and stems. horn() is the shared shape: three tall letters, three horns.
import math,json,sys
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
from shapely.affinity import translate,scale
import numpy as np
X=124                                     # x-height
def bez(p,n=18):
    P=np.array(p,float); t=np.linspace(0,1,n)[:,None]; k=len(P)
    return [tuple(x) for x in ((1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3] if k==4 else (1-t)**2*P[0]+2*(1-t)*t*P[1]+t*t*P[2])]
def soft(g,r=5,inn=3): return g.buffer(-r,quad_segs=12).buffer(r+inn,quad_segs=12).buffer(-inn,quad_segs=12)
def ring(cx,S,w=X,h=X): # squarish bowl, y down, baseline 0
    o=Point(0,0).buffer(1,quad_segs=40); o=scale(o,w/2,h/2); i=scale(Point(0,0).buffer(1,quad_segs=40),max(w/2-S,6),max(h/2-S*.94,6)); return translate(o.difference(i),cx,-h/2)
def stem(x,S,top,bot=0): return box(x,top,x+S,bot)
STYLE='horn'
def horn(x,S,base,top,lean,curve=0): # the top of a tall letter: a back plate like the logo's, or the horn that was compared with it
    if STYLE=='plate':
        m=x+S/2; h=base-top; return Polygon([(x,base),(x,base-h*.16),(m-S*.80,base-h*.52),(m+5,top),(m+S*.80,base-h*.52),(x+S,base-h*.16),(x+S,base)])
    L=bez([(x,base),(x-2,base-(base-top)*.45),(x+lean*.35,top+(base-top)*.25),(x+lean+S*.30,top)]); R=bez([(x+lean+S*.46,top+1),(x+lean*.55+S*.95,top+(base-top)*.45),(x+S,base-(base-top)*.30),(x+S,base)]); return Polygon(L+R).buffer(0)
def arch(x,S,w): # the n
    R=w/2; o=translate(scale(Point(0,0).buffer(1,quad_segs=40),R,R*.98),x+R,-X+R*.98); i=translate(scale(Point(0,0).buffer(1,quad_segs=40),R-S,R-S*.90),x+R,-X+R*.98+0)
    top=unary_union([o.difference(box(x-9,-X+R*.98,x+w+9,50)),box(x,-X+R*.98,x+w,0)]); hole=unary_union([i,box(x+S,-X+R*.98,x+w-S,9)]); return top.difference(hole)
def n_(x,S,w=112): return unary_union([arch(x,S,w),stem(x,S,-X),box(x,-X,x+w/2,-X+18)]),w
def u_(x,S,w=112):
    g,_=n_(0,S,w); g=scale(g,-1,-1,origin=(0,0)); return translate(g,x+w,-X),w
def d_(x,S,asc,w=X+2,hk=True,lean=34):
    st=x+w-S; g=[ring(x+X/2,S),stem(st,S,-X+6),box(x+X/2,-18,x+w,0)]
    g.append(horn(st,S,-X+8,asc,lean) if hk else stem(st,S,asc)); return unary_union(g),w
def k_(x,S,asc,hk=True,lean=34):
    w=118; up=Polygon([(x+S-4,-56),(x+66,-X),(x+114,-X),(x+58,-58)]); dn=Polygon([(x+40,-74),(x+72,-84),(x+120,0),(x+74,0),(x+36,-52)]); g=[stem(x,S,-X+6),horn(x,S,-X+8,asc,lean) if hk else stem(x,S,asc),up,dn,box(x+S-4,-74,x+52,-50)]
    return unary_union(g),w
def i_(x,S,hk=True):
    t=Polygon(bez([(x-4,-X-17),(x-3,-X-44),(x+S*.55,-X-62),(x+S+1,-X-70)])+bez([(x+S+6,-X-68),(x+S+1,-X-50),(x+S+2,-X-32),(x+S+3,-X-17)])).buffer(0) if hk else Point(x+S/2,-X-34).buffer(S*.56)
    return unary_union([stem(x,S,-X)]),S,t
def a_(x,S,w=X): return unary_union([ring(x+X/2,S),stem(x+w-S,S,-X),box(x+X/2,-18,x+w,0),box(x+X/2,-X,x+w,-X+18)]),w
def c_(x,S):
    g=ring(x+X/2,S); cut=Polygon([(x+X/2+6,-X/2),(x+X+40,-X/2-58),(x+X+40,-X/2+58)]); return g.difference(cut),X-10
def e_(x,S):
    g=ring(x+X/2,S); g=unary_union([g,box(x+S*.5,-X/2-S*.30,x+X-S*.45,-X/2+S*.30)]); cut=Polygon([(x+X/2+6,-X/2+S*.30),(x+X+30,-X/2+S*.30),(x+X+30,-X/2+64),(x+X/2+40,-X/2+S*.30+19)]); return g.difference(cut),X
def m_(x,S): a,_=n_(x,S,98); b,_=n_(x+98-S,S,98); return unary_union([a,b,box(x+49,-X,x+98,-X+18)]),196-S
def y_(x,S,w=108):
    g,_=u_(x,S,w); tail=LineString(bez([(x+w-S/2,-40),(x+w-S/2,44),(x+18,30)])).buffer(S*.46,cap_style=1); return unary_union([g,tail]),w
def path(g,d=1):
    out=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for r in [p.exterior,*p.interiors]: c=list(r.simplify(.12).coords)[:-1]; out+='M'+'L'.join(f'{x:.{d}f} {y:.{d}f}' for x,y in c)+'Z'
    return out
def rings(g): return [[list(map(lambda c:(round(c[0],2),round(c[1],2)),r.coords))[:-1] for r in [p.exterior,*p.interiors]] for p in (g.geoms if hasattr(g,'geoms') else [g])]
def dino(S,asc,hk=True,gap=12,ballr=None,lean=34):
    L=[];x=0; g,w=d_(x,S,asc,hk=hk,lean=lean); L.append(g); x+=w+gap; g,w,t=i_(x,S,hk); L+= [g,t]; x+=w+gap; g,w=n_(x,S); L.append(g); x+=w+gap; r=ballr or X/2+3; return L,(x+r,-X/2,r),x+2*r
def dunk(S,asc,hk=True,gap=12,lean=34):
    L=[];x=0
    for f in (lambda x:d_(x,S,asc,hk=hk,lean=lean),lambda x:u_(x,S),lambda x:n_(x,S),lambda x:k_(x,S,asc,hk=hk,lean=lean)): g,w=f(x); L.append(g); x+=w+gap
    return L,x-gap
def academy(S,gap=12):
    L=[];x=0
    for c in 'academy':
        g,w={'a':a_,'c':c_,'e':e_,'m':m_,'y':y_}[c](x,S) if c!='d' else d_(x,S,-196,lean=26); L.append(g); x+=w+gap
    return L,x-gap
