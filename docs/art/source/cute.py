# The cute look (CUTE=1), used by cast.py: a bigger, rounder head on a smaller body, larger eyes set lower,
# one smooth row of teeth, a small nose and a soft chin. Without CUTE the scripts draw the older pictures.
import re
# head size, and the body's width, depth and height
SIZE=dict(juno=(1.24,(.92,.95,.82)),ruby=(1.22,(.88,.93,.90)),amina=(1.20,(.90,.95,.80)),mei=(1.26,(.94,.95,.74)))
EXPOSURE=-.62
def sub(s,a,b):
    assert a in s,('cute',a[:70]); return s.replace(a,b)
def face(s,pose):
    s=re.sub(r'(d=smin\(d,g\.ell\(\(0,-\.14,-\.27\),)\([^)]*\)',r'\1(.80,.72,.50)',s)                      # a short, round jaw
    s=re.sub(r'g\.ell\(\(s\*\.44,-\.46,-\.36\),\([^)]*\)\)','g.ell((s*.50,-.46,-.33),(.36,.32,.29))',s)    # full cheeks
    s=sub(s,'g.ell((0,-.60,-.72),(.15,.14,.10))','g.ell((0,-.58,-.68),(.13,.12,.08))')
    s=sub(s,'g.ell((0,-.66,-.80),(.13,.09,.07))','g.ell((0,-.62,-.74),(.12,.08,.05))')
    s=re.sub(r'EX,EY,EZ,ER=[-.\d]+,[-.\d]+,[-.\d]+,[-.\d]+','EX,EY,EZ,ER=.400,-.545,-.065,.365',s)          # big eyes, low and wide
    s=re.sub(r'\(0,\.2\d,-1\.\d+\),\.27,\.\d+\)','(0,.22,-1.22),.25,.24)',s)                               # a short neck stays inside the jersey
    s=sub(s,"b.inputs['Coat Weight'].default_value=.25; b.inputs['Specular IOR Level'].default_value=.15","b.inputs['Coat Weight'].default_value=.05; b.inputs['Specular IOR Level'].default_value=.05")   # only the painted highlights shine
    s=sub(s,'(.28,.155,.235)','(.33,.165,.28)')
    s=re.sub(r'\(\.\d+ if s>0 else \.\d+\)\*q',"(.262 if s>0 else .262)*q",s); s=sub(s,'EZ-.185*q','EZ-.205*q'); s=sub(s,'dx/.305','dx/.345'); s=sub(s,'np.abs(dx)-.31','np.abs(dx)-.35'); s=sub(s,'+.10*dx','+.05*dx')
    s=sub(s,"(.33,'#050303'),(.36,","(.42,'#050303'),(.455,"); s=re.sub(r"\(\.47,'(#\w+)'\),\(\.57,'(#\w+)'\),\(\.63,",r"(.58,'\1'),(.70,'\2'),(.765,",s); s=sub(s,"(.655,'#0e0503'),(.69,","(.785,'#0e0503'),(.82,")
    s=sub(s,'e2[0].position=.31','e2[0].position=.40'); s=sub(s,'e2[1].position=.44','e2[1].position=.57'); s=sub(s,'e2.new(.60)','e2.new(.74)'); s=sub(s,'((-.26,-1,.30),.155,7.),((.22,-1,-.22),.07,2.)','((-.28,-1,.32),.20,7.),((.26,-1,-.26),.095,3.)')
    s=sub(s,'g.cap((0,-.84,.10),(0,-.93,-.20),.03,.05)','g.cap((0,-.84,.02),(0,-.90,-.20),.015,.035)') if 'g.cap((0,-.84,.10)' in s else s
    s=re.sub(r'g\.ell\(\(0,-\.985,-\.235\),\([^)]*\)\)','g.ell((0,-.955,-.235),(.072,.062,.054))',s)           # a button nose
    s=sub(s,'(.055,.062,.046)','(.040,.046,.034)'); s=sub(s,'(.020,.035,.016)','(.013,.026,.010)')
    s=sub(s,'np.linspace(-.20,.285,n)','np.linspace(-.22,.325,n)')
    s=sub(s,'z=.395+','z=.455+'); s=sub(s,'(.13+.50*u)','(.20+.36*u)')
    s=sub(s,'.011+.021*wu','.003+.004*wu'); s=sub(s,'.011+.013*wu','.007+.007*wu'); s=sub(s,'*.65,','*.12,')                       # thin, soft lips
    if not pose.startswith('oops'):                                                                           # a sweet open smile
        s=re.sub(r'W,ZC=[-.\d]+,[-.\d]+','W,ZC=.30,-.430',s); s=re.sub(r'return ZC\+[^\n]*','return ZC+1.25*x*x',s); s=s.replace('.255','.175')
    i=s.index('tg=smin(mg.ell('); j=s.index("bpy.ops.mesh.primitive_uv_sphere_add(radius=.40"); s=s[:i]+s[j:]                     # no tongue: her mouth is too small for one
    s=sub(s,'radius=.40,location=(0,-.36,-.56)','radius=.30,location=(0,-.42,-.50)')                            # the mouth's lining stays inside the chin
    if pose=='oops': s=sub(s,'W,ZC=.17,-.50','W,ZC=.115,-.50'); s=sub(s,'.10*np.sqrt','.05*np.sqrt'); s=s.replace('.255','.13')     # a small, soft "o"
    i=s.index('for s in (-1,1):\n    for x,w,hh in xsT:'); j=s.index("mg.mesh(teeth,'teeth'")                 # one smooth row of teeth
    s=s[:i]+"_w=W*.86; teeth=mg.path([(x,arc(x,yt)+.022,zmid(x)+(.05 if W<.13 else -.018)) for x in np.linspace(-_w,_w,25)],[.046*(1-.45*(abs(x)/_w)**3) for x in np.linspace(-_w,_w,25)],.004)\n"+s[j:]
    return s
def body(s):
    s=sub(s,'add(b.ell((0,.22,-2.05),(.66,.42,.62)))','add(b.ell((0,.26,-2.05),(.60,.34,.58)))')                # nothing shows through the jersey
    return sub(s,'add(b.ell((0,.28,-2.9),(.55,.40,.75)),.2)','add(b.ell((0,.32,-2.9),(.50,.32,.72)),.1)')
def arms(pj,pose):
    """Room for the bigger head: the ball goes higher in a leap, and further out to her side when she holds it."""
    if pose=='leap': return pj+'; WR={s:w+V3(0,0,.85) for s,w in WR.items()}; EL={s:w+V3(.14*s,0,.40) for s,w in EL.items()}; BC=BC+V3(0,0,.85)'
    if pose=='spin': return pj+'; WR[-1]=WR[-1]+V3(-.38,0,.05); EL[-1]=EL[-1]+V3(-.15,0,0); BC=BC+V3(-.42,0,.05)'
    return pj
# ---------- dinosaurs: used by kit.py and dinos.py
def eyes(s):
    """Larger irises and highlights, in the eye shared by every dinosaur."""
    s=sub(s,"(.33,'#050303'),(.36,","(.44,'#050303'),(.475,"); s=sub(s,"(.47,'#6e3510'),(.57,'#3c1a08'),(.63,","(.61,'#7a3c12'),(.73,'#3c1a08'),(.80,"); s=sub(s,"(.655,'#0e0503'),(.69,","(.82,'#0e0503'),(.855,")
    s=sub(s,'e2[0].position=.31','e2[0].position=.42'); s=sub(s,'e2[1].position=.44','e2[1].position=.60'); s=sub(s,'e2.new(.60)','e2.new(.78)'); s=sub(s,'((-.26,-1,.30),.155,7.),((.22,-1,-.22),.07,2.)','((-.28,-1,.32),.22,7.),((.26,-1,-.26),.10,3.)')
    return sub(s,"b.inputs['Coat Weight'].default_value=.25; b.inputs['Specular IOR Level'].default_value=.15","b.inputs['Coat Weight'].default_value=.05; b.inputs['Specular IOR Level'].default_value=.05")
def dino(t,who):
    if who=='rex':                                                       # no heavy brow, two rounded baby teeth
        t=sub(t," h=smin(h,k.cap((-.62,-.86,.62),(-.95,-.60,.66),.16,.14),.16); h=smin(h,k.cap((.62,-.86,.62),(.95,-.60,.66),.16,.14),.16)",'')
        t=sub(t,'for xx in (.09,.25,.40):','for xx in (.13,):'); t=sub(t,'zt-.15),.075,.018)','zt-.07),.085,.075)')
        t=sub(t,'EX,EY,EZ,ER=.56,-.66,.24,.34','EX,EY,EZ,ER=.60,-.64,.22,.43')
    else: t=sub(t,'EX,EY,EZ,ER=.66,-.62,.22,.40','EX,EY,EZ,ER=.66,-.62,.20,.46')
    if who=='trike' or who=='pogo':                                       # short, round baby horns
        t=sub(t,'(s*.66,-.72,1.10),(s*.70,-1.02,1.42),(s*.66,-1.34,1.60)],[.23,.18,.12,.045]','(s*.63,-.64,.96),(s*.66,-.78,1.14),(s*.66,-.90,1.24)],[.25,.22,.17,.11]')
        t=sub(t,'(0,-1.60,.26),(0,-1.70,.46)],[.17,.12,.045]','(0,-1.50,.13),(0,-1.55,.21)],[.15,.13,.09]')
    t=sub(t,'radius=.62,location=(0,-.62,-.62)','radius=.50,location=(0,-.64,-.60)')     # the mouth's lining stays inside the chin
    t=sub(t,'uz=EZ+.25-.85*','uz=EZ+.325-.80*'); t=sub(t,'lz=EZ-.25+.75*','lz=EZ-.265+.70*'); t=sub(t,'(.34,.20,.32)),.16)','(.38,.20,.36)),.16)')
    return t
def small(objs,neck=-.85,tall=.70,wide=.92):
    """A smaller body under the same head: everything below the neck shrinks toward it."""
    import numpy as np
    for o in objs:
        m=o.data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world); v=v@M[:3,:3].T+M[:3,3]
        w=np.clip((neck-v[:,2])/.8,0,1); w=(w*w*(3-2*w))[:,None]; n=v.copy(); n[:,2]=np.where(v[:,2]<neck,neck+(v[:,2]-neck)*tall,v[:,2]); n[:,:2]=v[:,:2]*(1-w*(1-wide))
        m.vertices.foreach_set('co',((n-M[:3,3])@np.linalg.inv(M[:3,:3]).T).ravel()); m.update()
def bounce(t,up):
    """Bounce: a bigger head on a shorter neck, wide open eyes and round cheeks."""
    t=sub(t,'EX,EY,EZ,ER=.44,-.50,.14,.345','EX,EY,EZ,ER=.45,-.49,.13,.405'); t=sub(t,'(.29,.18,.28)),.14)','(.33,.18,.32)),.14)')
    t=sub(t,'uz=EZ+.235-.95*','uz=EZ+.305-.80*'); t=sub(t,'lz=EZ-.225+.85*','lz=EZ-.240+.75*'); t=sub(t,'k.ell((s*.56,-.44,-.36),(.34,.34,.28))','k.ell((s*.60,-.44,-.34),(.38,.35,.31))')
    t=sub(t,'radius=.5,location=(0,-.48,-.50)','radius=.40,location=(0,-.50,-.48)'); t=sub(t,'KH=.80','KH=1.02'); t=sub(t,'math.radians(26 if not UP else 20)','math.radians(10)')
    return sub(t,'H_=V3(1.52,-.34,1.12) if not UP else V3(1.40,-.34,1.34)','H_=V3(1.28,-.42,1.12) if not UP else V3(1.16,-.42,1.32)')
FRINGE="""
def fringe(n):                                                            # a soft fringe that stops above her brows
    a=rng.uniform(-1.12,1.12,n); x0=np.sin(a)*.74; z0=1.04-.36*(np.abs(a)/1.12)**2; k=np.linspace(0,1,12); lock=.035*np.sin(a*19)
    x=x0[:,None]*(1+.10*k)+(.05+lock[:,None])*k**2; z=z0[:,None]*(1-k)+(.70-.13*np.abs(a)+rng.normal(size=n)*.025+lock*.6)[:,None]*k
    P=np.stack([x.ravel(),np.full(n*12,-.5),z.ravel()],-1); P[:,1]=g.front(D,P[:,0],P[:,2]); P,nn=push(P,.0); off=((.012+.040*rng.random(n))[:,None]*(.55+.6*np.sin(np.pi*(.15+.75*k)))).reshape(-1,1)
    strands('fringe',(P+nn*off).reshape(n,12,3),.0046,HD,.35)
fringe(9000)
"""
def hair(s,who):
    """Combed hair that stays dark under the lights, a fringe for Mei, and softer cloth for Safiya."""
    import re
    if who in ('mei','ruby'):
        s=re.sub(r"(strands\('scalp',scalp\(s,\d+,\.\d+\),\.\d+,)HM",r"\1HD",s); i=s.index("CAPM=M('cap'"); s=s[:i]+"HD=M('hairdark','#150d0b',.55,0,spec=.10)\n"+s[i:]
    if who=='mei': s=sub(s,'\ntail()\n','\ntail()\n'+FRINGE)
    if who=='amina':
        s=sub(s,'g.ell((s*.50,-.46,-.33),(.36,.32,.29))','g.ell((s*.44,-.46,-.33),(.32,.32,.28))'); s=sub(s,'(.80,.72,.50)','(.70,.72,.50)')
        s=sub(s,'EX,EY,EZ,ER=.400,-.545,-.065,.365','EX,EY,EZ,ER=.375,-.560,-.065,.345'); s=sub(s,'c_=smax(c_,-np.maximum(op*.7,hy_-.05),.06)','c_=c_-.035*np.exp(-((op-.13)/.07)**2)*(hy_<.2)+.014*np.sin(hx_*7+hz_*13)*np.clip(hz_-.3,0,1); c_=smax(c_,-np.maximum(op*.7,hy_-.05),.06)')   # a rolled hem round her face
        s=sub(s,'(hx_/.735)','(hx_/.80)'); s=sub(s,'sheen=.7,bump=.5,bs=150','sheen=0,bump=.6,bs=150'); s=sub(s,'c_=c_+.016*np.sin','c_=c_+.034*np.sin'); s=sub(s,'+.010*np.sin(hz_*15','+.022*np.sin(hz_*15')
    return s
