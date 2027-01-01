"""Parametric portrait. Measurements are in the supplied 403x538 front view.
y is measured down from the image top. +X is the figure's left.
Each position is on a 3D surface; the eye meshes have blink and smile keys.
"""
from math import pi,sin,cos,exp,sqrt
import bpy,math
def make_portrait(Part,R,M,tint,mix,sat,ease):
    scale=.00325
    def z(y):return 1.620+(33-y)*scale
    # y, radii, forward and backward extent of the head in mm.
    # Rounded jaw with a controlled inflection between lip and chin.
    keys=[
     (35,1,6,8),(38,40,33,74),(48,81,69,116),(63,100,91,137),
     (74,101,102,135),(82,98,102,127),(89,93,100,117),
     (96,85,100,105),(100,80,104,94),(104,75,103,84),
     (108,69,100,72),(111,63,99,57),(114,55,95,40),(116,46,92,6),
     (118,34,89,-26),(120,21,87,-59),(121.35,12,85,-66),(122.1,1,82,-80)]
    def profile(y):
        j=next((k for k in range(len(keys)-1) if y<=keys[k+1][0]),len(keys)-2)
        a,b,c,d=[keys[i] for i in (max(0,j-1),j,j+1,min(j+2,len(keys)-1))]
        h=c[0]-b[0];t=sat((y-b[0])/h)
        f=[]
        for i in range(1,4):
            m=(c[i]-a[i])/(c[0]-a[0])
            n=(d[i]-b[i])/(d[0]-b[0])
            f.append(.001*(b[i]+(c[i]-b[i])*ease(t)+h*t*(1-t)*(m*(1-t)-n*t)))
        # Set the back of the skull slightly inside the tied hair near the crown.
        f[2]-=.0046*exp(-((y-48.)/10.)**2)
        f[0]*=1.-.034*exp(-((y-48.)/8.7)**2)
        return f
    def surface(x,y):
        rad,f,b=profile(y)
        u=sat(abs(x)/rad)
        # The cheek is fuller than a sphere; the nose is built into the same mesh.
        front=.5*(b-f)-.5*(b+f)*sqrt(1-u**(2.36+1.16*exp(-((y-89.)/10.5)**2)))
        nose=.0145*exp(-(x/.009)**2-abs((y-101.35)/3.05)**1.55)
        bridge=.0034*exp(-(x/.013)**2-((y-96.)/6.8)**2)
        socket=.003*exp(-((abs(x)-.052)/.029)**2-((y-88)/7.6)**2)
        return front-nose-bridge+socket
    def xyz(u,y,lift=0.):
        x=scale*u
        return (x,surface(x,y)-lift,z(y))
    def dense(p):
        for poly in p.data.polygons:poly.use_smooth=True
    head=Part()
    rings=[]
    for j in range(91):
        y=35+(122.1-35)*.5*(1-cos(pi*j/90))
        rad,f,back=profile(y)
        row=[]
        for i in range(96):
            th=pi*2*i/96
            x=rad*sin(th)
            depth=surface(x,y) if cos(th)>=0 else .5*(back-f)-cos(th)*.5*(back+f)
            tone=mix(tint('FBEBDD'),tint('E9C8B6'),.35*abs(sin(th))**2+.27*ease((y-112)/10))
            blush=exp(-((abs(x)-.055)/.025)**2-((y-99)/5.)**2)
            tone=mix(tone,tint('F1AE98'),.22*blush)
            tone=mix(tone,tint('B48274'),.20*ease((87-y)/13)*ease((.052-depth)/.08))
            tone=mix(tone,tint('C77C68'),.23*exp(-(x/.0035)**2-((y-101.7)/1.07)**2))
            tone=mix(tone,tint('D7988C'),.28*exp(-(x/.017)**2-((y-111.2)/.99)**2))
            row.append(head.vertex((x,depth,z(y)),tone,{'Cranium':1.}))
        rings.append(row)
    head.loft(rings,False)
    for ring,cy,y in [(rings[0],.001,34.85),(rings[-1],-.081,122.17)]:
        k=head.vertex((0.,cy,z(y)),'FAE4D2',{'Cranium':1.})
        for j in range(len(ring)):head.f.append((k,ring[j-1],ring[j]))
    h=head.object('Sakura_Head',2)
    dense(h)
    parts=Part()
    closed=[];smile=[]
    def dot(u,y,lift,c,blink,grin=None):
        idx=parts.vertex(xyz(u,y,lift),c,{'Cranium':1.})
        closed.append(xyz(u,blink,lift))
        smile.append(xyz(u,grin if grin!=None else y,lift))
        return idx
    def strip(rows):
        for before,after in zip(rows,rows[1:]):
            for a,b,c,d in zip(before,before[1:],after,after[1:]):
                parts.f.append((a,b,d,c))
    def iris_color(x,y,side,w):
        dx=(x-15.45)/5.48;dy=(y-89.1)/7.70
        r=math.hypot(dx,dy)
        outer=mix(tint('FFFDF7'),tint('CEBAB3'),.66*ease((-dy+.13)/.91)+.20*w)
        ir=mix(tint('10205C'),tint('17469E'),ease((dy+.69)/.97))
        ir=mix(ir,tint('5FCAED'),ease((dy-.15)/.64))
        glow=exp(-((r-.67)/.20)**2)*ease((dy-.01)/.47)
        ir=mix(ir,tint('A9F8FB'),.40*glow)
        ir=mix(ir,tint('0F2B6B'),.86*(1-ease((math.hypot(dx*1.53,(dy+.11)*1.49)-.29)/.42)))
        ir=mix(ir,tint('202342'),.77*ease((r-.78)/.19))
        ir=mix(ir,outer,ease((r-.95)/.09))
        shine=math.hypot((dx+.51*side)/.22,(dy+.39)/.120)
        ir=mix(ir,tint('FFFDF8'),.96*(1-ease((shine-.58)/.58)))
        ir=mix(ir,tint('E6FAFF'),.66*exp(-((dx-.46*side)/.094)**2-((dy-.44)/.077)**2))
        return ir
    for s in (-1,1):
        def contour(t):
            h=sqrt(max(0,1-t*t))
            return 89.23-7.12*h**.78-.85*t,89.23+7.45*h-.70*t,93.8-2.61*t*t-.7*t
        # Dense curved patch follows the orbit even in profile. No image planes.
        rows=[]
        for i in range(57):
            t=(i/56-.5)*1.998
            x=15.78+7.72*t
            top,bot,cover=contour(t)
            row=[]
            for k in range(43):
                v=k/42;y=top+v*(bot-top)
                c=iris_color(x,y,s,abs(t)**4)
                lift=.0012+.0031*(1-t*t)*sin(pi*v)
                row.append(dot(s*x,y,lift,c,cover-.13*(1-v),y-.88*ease(v)))
            rows.append(row)
        strip(rows)
        rows=[]
        for i in range(53):
            t=(i/52-.5)*1.999
            top,bot,cover=contour(t)
            x=15.78+7.72*t
            thickness=(1.91+.96*t)*max(.09,1.-t*t)**.34
            row=[]
            for j in range(4):
                v=j/3
                y=top+.54-v*thickness
                c=mix(tint('30212B'),tint('513640'),v*v)
                row.append(dot(s*x,y,.0051,c,cover+.37-v*(.88+thickness*.43)))
            rows.append(row)
        strip(rows)
        # Tapered corner lashes and lid crease.
        for x0,y0,x1,y1,thick in [(20.1,83,23.2,80.4,1.13),(21.3,84.1,24.4,82.5,1.4),(22.0,86,24.6,85.0,.96)]:
            rows=[]
            for j in range(10):
                t=j/9
                x=x0+(x1-x0)*t;y=y0+(y1-y0)*t+.57*sin(pi*t)
                rows.append([dot(s*x,y+q*thick*(1.-t*.97),.00525+.00044*(x0-20.),'31262B',91.45-t+q*.63*(1.-t*.97)) for q in [-.5,.5]])
            strip(rows)
        for typ in [0,1,2]:
            rows=[]
            for j in range(37):
                t=j/36
                x=6+16*t if typ==0 else (10.4+10.4*t if typ==1 else 13.8+7.62*t)
                if typ==0:y=76.8-2.3*sin(t*pi)-.45*t
                elif typ==1:y=80.1-2.1*sin(t*pi)-.8*t
                else:y=contour((x-15.78)/7.72)[1]-.12
                v=(.043+sin(pi*t)**.53)*[.92,.34,.32][typ]
                c=['71504A','C99D8D','906D62'][typ]
                rows.append([dot(s*x,y+q*v,.002,c,(y if typ!=2 else contour((x-15.78)/7.72)[2])+q*v) for q in [-.5,.5]])
            strip(rows)
    for s in [-1,1]:
        rows=[]
        for j in range(19):
            t=j/18
            x=.13+4.13*t;y=111.22-.44*t*t
            h=(.15+.47*sin(pi*t))*.5
            c=mix(tint('B37365'),tint('EBC8B6'),.39*sat(1-t*2))
            rows.append([dot(s*x,y+v*h,.001,c,y+v*h,y+v*h-1.56*t*t) for v in (-1,1)])
        strip(rows)
    d=parts.object('Sakura_Expressions',0)
    # Orthographic UV charts give the morph mesh valid tangents in GLB.
    uv=d.data.uv_layers.new(name='Face')
    for i,loop in enumerate(d.data.loops):
        p=d.data.vertices[loop.vertex_index].co
        uv.data[i].uv=(.5+5.4*p.x,(p.z-1.32)*5.4)
    d.shape_key_add(name="Basis")
    for name,vs in [('Blink',closed),('Smile',smile)]:
        k=d.shape_key_add(name=name,from_mix=False)
        for i,p in enumerate(vs):k.data[i].co=p
    return h
