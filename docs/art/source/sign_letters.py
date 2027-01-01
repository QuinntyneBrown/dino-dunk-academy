# The wordmark outlines for the 3D sign, with a gap where the ball goes.  python sign_letters.py sign.json   (needs shapely and numpy)
import json,sys; from letters import *
S=42; a,b,w=dino(S,-232); d,w2=dunk(S,-232); A,wa=academy(38)
off=lambda L,dx,dy:[translate(soft(g,5,3),dx,dy) for g in L]; In=lambda g,q:g.buffer(-q,quad_segs=10).simplify(.25)
back=unary_union([g.buffer(16,quad_segs=10) for g in off(a,0,0)+off(d,0,252)]).buffer(5).buffer(-5)
back=Polygon(back.exterior) if back.geom_type=='Polygon' else unary_union([Polygon(p.exterior) for p in back.geoms])
json.dump(dict(top=[rings(In(g,11)) for g in off(a,0,0)],low=[rings(In(g,11)) for g in off(d,0,252)],ball=b,width=w2,back=rings(In(back,5)),acad=[rings(In(soft(g,3,2),7)) for g in A],awidth=wa),open(sys.argv[1],'w'))
# and in one line, for the top of the opening: dino dunk, with academy on a plaque below
g_=58; line=off(a,0,0); more=off(d,w+g_,0); W=w+g_+w2; A2,wa2=academy(38)
lb=unary_union([g.buffer(16,quad_segs=10) for g in line+more]+[Point(b[0],b[1]).buffer(b[2]+13)]).buffer(6).buffer(-6)
lb=Polygon(lb.exterior) if lb.geom_type=='Polygon' else unary_union([Polygon(p.exterior) for p in lb.geoms])
json.dump(dict(top=[rings(In(g,11)) for g in line],low=[rings(In(g,11)) for g in more],ball=b,width=W,back=rings(In(lb,5)),acad=[rings(In(soft(g,3,2),7)) for g in A2],awidth=wa2),open(sys.argv[2],'w')) if len(sys.argv)>2 else None
