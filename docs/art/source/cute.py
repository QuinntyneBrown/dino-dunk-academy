# The cute look (CUTE=1), used by cast.py: a bigger, rounder head on a smaller body, larger eyes set lower,
# one smooth row of teeth, a small nose and a soft chin. Without CUTE the scripts draw the older pictures.
import re
# head size, and the body's width, depth and height
SIZE=dict(juno=(1.27,(.98,1.0,.74)),ruby=(1.25,(.93,.98,.80)),amina=(1.23,(.96,1.0,.73)),mei=(1.28,(1.0,1.0,.69)))
EXPOSURE=dict(juno=-.62,ruby=-.66,amina=-.80,mei=-1.0)             # lighter skin needs less light, or her blush washes out
def sub(s,a,b):
    assert a in s,('cute',a[:70]); return s.replace(a,b)
def face(s,pose):
    s=re.sub(r'(d=smin\(d,g\.ell\(\(0,-\.14,-\.27\),)\([^)]*\)',r'\1(.70,.71,.47)',s)                      # a short, round jaw
    s=re.sub(r'g\.ell\(\(s\*\.44,-\.46,-\.36\),\([^)]*\)\)','g.ell((s*.45,-.48,-.28),(.34,.33,.29))',s)    # full cheeks
    s=sub(s,'g.ell((0,-.60,-.72),(.15,.14,.10))','g.ell((0,-.52,-.60),(.16,.14,.10))')
    s=sub(s,'g.ell((0,-.66,-.80),(.13,.09,.07))','g.ell((0,-.52,-.60),(.15,.13,.09))')
    s=re.sub(r'EX,EY,EZ,ER=[-.\d]+,[-.\d]+,[-.\d]+,[-.\d]+','EX,EY,EZ,ER=.385,-.560,-.065,.355',s)          # big eyes, low and wide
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
    s=s.replace("strands('fly'","0 and strands('fly'")                       # no stray hairs
    s=sub(s,'le=(.030+.085*','le=(.022+.050*')                                                                # short, neat lashes
    if pose.startswith('call'): s=happy(s)
    else: s=sub(s,'Z-(uz+.105-.25*dx**2)','Z-(uz+.105-.25*dx**2+1.8*np.clip(dx-.25,0,.3))'); s=sub(s,'(lz-.10)-Z','(lz-.10-1.8*np.clip(dx-.25,0,.3))-Z')   # skin covers the eye's outer side
    if pose.startswith('oops'):                                                                               # so close! brows up in the middle
        s=sub(s,'+lift+rng','+.13*(1-u)**1.5-.02+rng')
    i=s.index('tg=smin(mg.ell('); j=s.index("bpy.ops.mesh.primitive_uv_sphere_add(radius=.40"); s=s[:i]+s[j:]                     # no tongue: her mouth is too small for one
    s=sub(s,'radius=.40,location=(0,-.36,-.56)','radius=.30,location=(0,-.42,-.50)')                            # the mouth's lining stays inside the chin
    if pose=='oops': s=sub(s,'W,ZC=.17,-.50','W,ZC=.20,-.440'); s=sub(s,'-1.2*x*x','1.6*x*x'); s=sub(s,'.10*np.sqrt','.004*np.sqrt'); s=s.replace('.255','.085')     # a small, hopeful smile
    i=s.index('for s in (-1,1):\n    for x,w,hh in xsT:'); j=s.index("mg.mesh(teeth,'teeth'")                 # one smooth row of teeth
    s=s[:i]+"_w=W*.86; teeth=mg.path([(x,arc(x,yt)+.022,zmid(x)+(.05 if W<.22 else -.018)) for x in np.linspace(-_w,_w,25)],[.046*(1-.45*(abs(x)/_w)**3) for x in np.linspace(-_w,_w,25)],.004)\n"+s[j:]
    return s
def happy(s):
    """Eyes closed in two happy arches."""
    i=s.index('    q=1-np.clip(np.abs(dx/'); j=s.index('\n',i); s=s[:i]+'    c_=EZ-.085+.20*(1-np.clip(np.abs(dx/.30),0,1)**2); return c_,c_-.004'+s[j:]
    s=sub(s,'Z-(uz+.105-.25*dx**2)','Z-(uz+.60)'); s=sub(s,'(lz-.10)-Z','(lz-.60)-Z'); i=s.index('# lashes along the upper lid')
    return s[:i]+"""for s in (-1,1):
    dx=np.linspace(-.27,.29,30); z=rims(dx,s)[0]; R=ER+.050; y=EY-np.sqrt(np.clip(R*R-dx**2-(z-EZ)**2,.0001,None)); gl=G((min(s*EX-.4,s*EX+.4),EY-.6,EZ-.4),(s*EX+.4,EY+.1,EZ+.4),.008); gl.mesh(gl.path(list(zip(s*EX+s*dx,y,z)),.034-.020*np.abs(np.linspace(-1,1,30))**3,.004),'lash line',M('lashline','#140a08',.6,0,spec=.1))
"""+s[i:]
def body(s):
    """Chubby arms, legs and hands, all in the same skin as her face."""
    for a,b in (('b.cap(SH[s],EL[s],.205,.165)','b.cap(SH[s],EL[s],.245,.215)'),('b.cap(EL[s],d1,.160,.180)','b.cap(EL[s],d1,.215,.215)'),('b.cap(d1,WR[s],.180,.118)','b.cap(d1,WR[s],.215,.150)'),
                ('b.cap(HP[s],KN[s],.36,.235)','b.cap(HP[s],KN[s],.37,.30)'),('b.cap(KN[s],d1,.225,.235)','b.cap(KN[s],d1,.30,.285)'),('b.cap(d1,AN2[s],.235,.145)','b.cap(d1,AN2[s],.285,.215)'),('b.sph(KN[s]+V3(0,-.05,.02),.20)','b.sph(KN[s],.10)'),
                ('.172,.160,wb','.225,.205,wb'),(".172,.160,M('band2'",".225,.205,M('band2'"),('AN2[s]+lg*.05,.205,.185,wb','AN2[s]+lg*.05,.255,.225,wb'),
                ("SK.name='skinb'","SK.name='skinb'; SK.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.08")): s=sub(s,a,b)
    i=s.index('# open, happy hand'); h=s[i:]; h=h.replace('b.cap(WR[1],pc,.125,.15)','b.cap(WR[1],pc,.15,.175)').replace('.135,.135)','.165,.165)').replace('[(.55,.44),(.18,.52),(-.17,.49),(-.52,.38)]','[(.62,.37),(.21,.43),(-.20,.42),(-.60,.34)]').replace('.080,.058)','.096,.080)').replace('.095,.066)','.106,.088)')
    s=s[:i]+h
    s=sub(s,'add(b.ell((0,.22,-2.05),(.66,.42,.62)))','add(b.ell((0,.26,-2.05),(.60,.34,.58)))')                # nothing shows through the jersey
    return sub(s,'add(b.ell((0,.28,-2.9),(.55,.40,.75)),.2)','add(b.ell((0,.32,-2.9),(.50,.32,.72)),.1)')
def arms(pj,pose):
    """Room for the bigger head: the ball goes higher in a leap, and further out to her side when she holds it."""
    if pose=='leap': return pj+'; WR={s:w+V3(0,0,1.12) for s,w in WR.items()}; EL={s:w+V3(.14*s,0,.52) for s,w in EL.items()}; BC=BC+V3(0,0,1.12)'
    if pose=='spin': return pj+'; WR[-1]=WR[-1]+V3(-.38,0,.05); EL[-1]=EL[-1]+V3(-.15,0,0); BC=BC+V3(-.42,0,.05)'
    if pose=='oops': return pj+'; WR={s:V3(.90*s,-.74,-2.42) for s in (-1,1)}; EL={s:V3(1.34*s,.02,-2.80) for s in (-1,1)}'                # hands up in hope, low enough not to shade her face
    if pose=='call-juno': return pj+'; KN={-1:V3(-.70,-.50,-4.50),1:V3(.66,-.60,-4.42)}; AN2={-1:V3(-.86,.55,-5.24),1:V3(.84,.52,-5.20)}'         # a real jump for joy
    return pj
TILT={'ready-juno':-8,'ready-amara':7,'ready-safiya':-7,'ready-mei':7,'oops':8,'oops-amara':7,'oops-safiya':7,'oops-mei':-7}                        # a tilted head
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
    t=sub(t,'uz=EZ+.25-.85*','uz=EZ+.405-.62*'); t=sub(t,'lz=EZ-.25+.75*','lz=EZ-.270+.70*'); t=sub(t,'(.34,.20,.32)),.16)','(.38,.20,.36)),.16)')
    oops='V3(s*1.50,-1.22,-.72)' in t; w,dp=(.25,.13) if oops else (.46,.30)                                  # a smaller, softer mouth, with its own shape for a near miss
    t=sub(t,'W,ZC=.60,-.52','W,ZC=%s,-.50'%w); t=re.sub(r'\.[24]0\*np\.clip\(1-\(x/W\)',('%s*np.clip(1-(x/W)'%dp),t); t=re.sub(r'\.[24]0\*q\*\*\.62','%s*q**.62'%dp,t); t=sub(t,'h=smax(h0,-hole,.07)','h=smax(h0,-hole,.05)')
    i=t.index('tq=',t.index('mg2=G(')); j=t.index('; smooth(mg2.mesh(tq'); t=t[:i]+('tq=mg2.ell((0,-.90,-.90),(.05,.05,.03))' if oops or '_P=1' in t else 'tq=mg2.ell((0,-.98,-.74),(.24,.30,.075),-.1)')+t[j:]
    if oops: t=sub(t,'mg2.mesh(tt_,','0 and mg2.mesh(tt_,')
    t=t.replace("bu.inputs['Strength'].default_value=.32","bu.inputs['Strength'].default_value=.07"); t=sub(t,"smooth(TB,3)","smooth(TB,10)"); t=t.replace('ho=ho+.008*np.sin(hg.z*42); ','')      # smooth skin and horns
    for a,b in (('[.34,.27,.24]','[.38,.35,.29]'),('[.29,.21,.17]','[.36,.32,.28]'),('vv*.34,.15,.105','vv*.30,.17,.14'),('vv*.27,.115,.080','vv*.25,.16,.135')): t=t.replace(a,b)
    a='hh=smin(hh,k.ell(l2+V3(0,-.20,-.02),(.38,.46,.27)),.14)'; t=sub(t,a,'hh=smin(hh,k.ell(l2+V3(0,-.22,-.02),(.46,.52,.32)),.14); TOES=globals().setdefault("TOES",[]); TOES+=[l2+V3(q_,-.66-.04*(q_==0),-.12) for q_ in (-.25,0,.25)]\n    for q_ in TOES[-3:]: hh=smin(hh,k.ell(q_,(.15,.16,.13)),.05)')
    a='    return c\npaint(TB,tcx)'; t=sub(t,a,'    for q_ in TOES: mix(np.clip((.125-np.sqrt((x-q_[0])**2+((z-q_[2])*1.1)**2+np.maximum(0,y-q_[1]+.05)**2*4))/.025,0,1),"#fff3e0")\n'+a)
    t=sub(t,'**2+.08*dx; lz=EZ-.270+.70*dx**2+.08*dx','**2-.09*dx; lz=EZ-.270+.62*dx**2-.05*dx')   # lids droop outwards, never a scowl
    t=sub(t,'radius=.50,location=(0,-.64,-.60)','radius=.40,location=(0,-.66,-.56)'); t=t.replace('(0,-.90,-.90),(.05,.05,.03)','(0,-.50,-.50),(.05,.05,.03)')   # nothing pokes through the chin
    if who=='rex': t=sub(t,'EX,EY,EZ,ER=.60,-.64,.22,.43','EX,EY,EZ,ER=.53,-.70,.17,.43'); t=sub(t,'(.98,.72,.52)','(.84,.66,.45)'); t=sub(t,'(1.10,1.10,1.06)','(1.16,1.12,1.14)')   # closer eyes, a bigger brow, smaller jowls
    else: t=t.replace('(s*.63,-.64,.96),(s*.66,-.78,1.14),(s*.66,-.90,1.24)','(s*.63,-.60,.94),(s*.65,-.70,1.06),(s*.65,-.78,1.13)')   # stubbier horns
    t=sub(t,'for t_ in (-.55,0,.55)','for t_ in (-.80,0,.80)')                                                 # mitten hands with three fingers
    t=t.replace('vv*.30,.17,.14','vv*.43,.15,.135').replace('vv*.25,.16,.135','vv*.41,.145,.13').replace('if s>0 else V3(s*1.05,-1.22,-1.72)','if s>0 else V3(s*1.78,-.70,-.62)').replace('a1=V3(s*1.42,-.25,-2.02);','a1=V3(s*1.42,-.25,-2.02) if s>0 else V3(s*1.60,-.35,-1.66);')
    t=t.replace('a1=V3(s*1.62,-.62,-1.62); a2=V3(s*1.50,-1.22,-.72)','a1=V3(s*1.56,-.55,-1.86); a2=V3(s*1.34,-1.12,-1.16)')   # listening: a hand at the ear. Near miss: hands to the cheeks
    i=t.index('    return c\npaint(tj,tjc)'); return t[:i]+'    a_=np.arctan2(x,z+1.98); c=lay(c,np.where(y<.1,np.hypot(x,(z+1.98)*.9)-(.235+.075*np.cos(5*a_)),1.),"%s")\n'%('#ffb02e' if who=='rex' else '#ff6fb0' if who=='trike' else '#ffd84a')+t[i:]
def small(objs,neck=-.85,tall=.62,wide=.98):
    """A smaller body under the same head: everything below the neck shrinks toward it."""
    import numpy as np
    for o in objs:
        m=o.data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world); v=v@M[:3,:3].T+M[:3,3]
        w=np.clip((neck-v[:,2])/.8,0,1); w=(w*w*(3-2*w))[:,None]; n=v.copy(); n[:,2]=np.where(v[:,2]<neck,neck+(v[:,2]-neck)*tall,v[:,2]); n[:,:2]=v[:,:2]*(1-w*(1-wide))
        m.vertices.foreach_set('co',((n-M[:3,3])@np.linalg.inv(M[:3,:3]).T).ravel()); m.update()
def bounce(t,up):
    """Bounce: a bigger head on a shorter neck, wide open eyes and round cheeks."""
    t=sub(t,'EX,EY,EZ,ER=.44,-.50,.14,.345','EX,EY,EZ,ER=.45,-.49,.13,.405'); t=sub(t,'(.29,.18,.28)),.14)','(.33,.18,.32)),.14)')
    t=sub(t,'uz=EZ+.235-.95*','uz=EZ+.385-.62*'); t=sub(t,'lz=EZ-.225+.85*','lz=EZ-.245+.72*'); t=t.replace('**2+.06*dx','**2-.07*dx')                 # open lids that droop outwards, never a frown
    t=sub(t,'W,ZC=(.50,-.40) if UP else (.44,-.44); DP=.40 if UP else .15','W,ZC=(.43,-.40) if UP else (.38,-.43); DP=.32 if UP else .17'); t=sub(t,'(0,yf+.14,-.70),(.27,.34,.09),-.25','(0,yf+.22,-.655),(.22,.30,.07),-.1')
    t=sub(t,"bu.inputs['Strength'].default_value=.22","bu.inputs['Strength'].default_value=.06"); t=sub(t,'smooth(body,3)','smooth(body,10)'); t=sub(t,'smooth(hd,3)','smooth(hd,8)'); t=sub(t,'k.ell((s*.56,-.44,-.36),(.34,.34,.28))','k.ell((s*.60,-.44,-.34),(.38,.35,.31))')
    t=sub(t,'radius=.5,location=(0,-.48,-.50)','radius=.40,location=(0,-.50,-.48)'); t=sub(t,'KH=.80','KH=1.05'); t=sub(t,'(-1.98,.16,.12),(-2.30,.14,.66)]','(-1.92,.16,.10),(-1.98,.14,.62),(-1.62,.12,.78)]'); t=sub(t,'(-2.10,.16,-.25),(-2.45,.14,.35)]','(-2.06,.16,-.18),(-2.12,.14,.38),(-1.76,.12,.56)]'); t=sub(t,'[.40,.27,.17,.085]','[.40,.28,.20,.15,.12]')   # a curled tail
    t=sub(t,'[w,w*.80,w*.46,w*.14]','[w,w*.96,w*.84,w*.62]'); t=sub(t,'((math.radians(160),.95,.32),(math.radians(116),1.30,.40),(math.radians(74),.98,.32))','((math.radians(166),.46,.20),(math.radians(138),.56,.23),(math.radians(108),.60,.24))'); t=sub(t,'(r-1.15)/.95','(r-1.05)/.40')   # round little plates
    t=sub(t,'((.72,.45,-.6),(1.36,.50,-1.02))','((.72,.45,-.58),(1.38,.30,-.70))'); t=sub(t,'((.66,-.5,-.62),(1.28,-.95,-.92))','((.66,-.5,-.62),(1.26,-.95,-.74))'); t=sub(t,'math.radians(26 if not UP else 20)','math.radians(10)')
    return sub(t,'H_=V3(1.52,-.34,1.12) if not UP else V3(1.40,-.34,1.34)','H_=V3(1.28,-.42,1.12) if not UP else V3(1.16,-.42,1.32)')
FRINGE="""
def fringe(n):                                                            # a soft fringe that stops above her brows
    a=rng.uniform(-1.12,1.12,n); x0=np.sin(a)*.74; z0=1.04-.36*(np.abs(a)/1.12)**2; k=np.linspace(0,1,12); lock=.035*np.sin(a*19)
    x=x0[:,None]*(1+.10*k)+(.05+lock[:,None])*k**2; z=z0[:,None]*(1-k)+(.80-.15*np.abs(a)+rng.normal(size=n)*.025+lock*.6)[:,None]*k
    P=np.stack([x.ravel(),np.full(n*12,-.5),z.ravel()],-1); P[:,1]=g.front(D,P[:,0],P[:,2]); P,nn=push(P,.0); off=((.012+.040*rng.random(n))[:,None]*(.55+.6*np.sin(np.pi*(.15+.75*k)))).reshape(-1,1)
    strands('fringe',(P+nn*off).reshape(n,12,3),.0046,HD,.35)
fringe(9000)
"""
def hair(s,who):
    """Combed hair that stays dark under the lights, a fringe for Mei, and softer cloth for Safiya."""
    s=re.sub(r'(?m)^wisps\(\d+\)','wisps(50)',s)
    if who in ('mei','ruby'):
        s=re.sub(r"(strands\('scalp',scalp\(s,\d+,\.\d+\),\.\d+,)HM",r"\1HD",s); i=s.index("CAPM=M('cap'"); s=s[:i]+"HD=M('hairdark','#150d0b',.55,0,spec=.10)\n"+s[i:]
    if who=='mei': s=sub(s,'\ntail()\n','\ntail()\n'+FRINGE)
    if who=='amina':
        s=sub(s,'g.ell((s*.45,-.48,-.28),(.34,.33,.29))','g.ell((s*.44,-.46,-.33),(.32,.32,.28))'); s=sub(s,'(.70,.71,.47)','(.66,.71,.47)')
        s=sub(s,'EX,EY,EZ,ER=.385,-.560,-.065,.355','EX,EY,EZ,ER=.365,-.570,-.065,.335'); s=sub(s,'c_=smax(c_,-np.maximum(op*.7,hy_-.05),.06)','c_=c_-.035*np.exp(-((op-.13)/.07)**2)*(hy_<.2)+.014*np.sin(hx_*7+hz_*13)*np.clip(hz_-.3,0,1); c_=smax(c_,-np.maximum(op*.7,hy_-.05),.06)')   # a rolled hem round her face
        s=sub(s,'(hx_/.735)','(hx_/.80)'); s=sub(s,'sheen=.7,bump=.5,bs=150','sheen=0,bump=.6,bs=150'); s=sub(s,'c_=c_+.016*np.sin','c_=c_+.034*np.sin'); s=sub(s,'+.010*np.sin(hz_*15','+.022*np.sin(hz_*15')
    return s
