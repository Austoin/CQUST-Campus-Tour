"""Building-specific roof profiles, courts, machine halls and staff housing."""
from architecture import *

def stairscreen(b,x,w=3.18):
    z=b.d*.5
    b.part(x,z+.24,w,.68,.045,b.h+.86,white)
    b.part(x,z+.628,w*.59,.15,.17,b.h+.63,'386478')
    b.part(x,z+.31,w+.36,1.14,b.h+.87,.19,metal)
    for i in range(b.n):
        b.part(x,z+.745,w*.71,.16,i*b.step+.04,.15,'adc6c7')
    b.part(x,z+.824,.072,.076,0,b.h+.89,'a6b5b2')
    bound(b.p(x,z+.43),w,.86,b.a,b.h)
def orange(b,x,y,w,h):
    z=b.d*.5+.4
    for k in (-1,1):
        b.part(x+k*w*.5,z,.38,.50,y,h,amber)
        b.part(x,z,w+.37,.5,y+(k+1)*h/2-.18,.415,amber)
    if h>6.:b.part(x,z,w+.37,.50,y+h*.5,.35,amber)
def pergola(b,x,z,w,d,y):
    for j in (-1,1):
        for k in (-1,1):b.part(x+w*j*.48,z+k*d*.46,.25,.25,y,2.7,ivory)
    for i in range(int(w/.72)):
        b.part(x+i*.72-w*.47,z,.169,d+.31,y+2.7,.26,ivory)
    b.part(x,z,w+.64,.26,y+2.51,.21,charcoal)
def drum(code,uv,r,n,tone='478092',height=3.95,turn=0):
    o=P(*uv);a=NORTH+radians(turn);h=n*height;segments=36
    corners=[V(o,r,0,a+i*2*pi/segments) for i in range(segments)]
    register('%02d_%s'%(C.zone,code),o,2*r,2*r,a,h,'class',n,corners)
    cyl(o,r,-.07,h,tone,segments)
    for j in range(n):
        y=j*height
        cyl(o,r+.42,y,.46,ivory,segments)
        cyl(o,r+.11,y+height*.71,.131,metal,segments)
    for i,p in enumerate(corners):
        cyl(p,.128 if i%3 else .27,0,h,chalk,7)
        barrier(p,corners[i-1],.36,h,1)
    cyl(o,r+.58,h-.37,.59,white,segments)
    cyl(o,r+.14,h+.21,.371,'a9b3b1',segments)
    if code=='Lakeside':
        for j in range(9):
            f=pi*2*(j/36)+NORTH
            base=V(o,0,-r,f)
            cyl(base,.38,.05,h+.33,'d6d4ce',8,.339)
        for i in range(5):
            p=V(o,i*2.65-5.3,-r+.04,NORTH)
            box(p,2.65,2.46,8.6,.177,'bf6f46',NORTH)
        for x in (-6.,6.):
            box(V(o,x,-r+1.27,NORTH),.443,1.35,.046,9.,'e2cfb3',NORTH)
    else:cyl(o,r*.64,h+.59,.692,'7d9ca3',segments,r*.36)
    return o

def factory(code,uv,w,d,title,tone,turn=0,height=8.0):
    b=Wing(code,uv,w,d,1,turn,'Wall','None','d7d8d1',title,'gym' if code=='Tennis' else 'lab',height,ends='Wall')
    h=b.h
    for s in (-1,1):
        z=s*(d*.5+.56)
        def pt(x,r):return (*b.p(x,z*r),h+1.76*(1.-r))
        for i in range(int(w/.8)+2):
            x=i*.8-w*.5-.55
            face([pt(x,1),pt(x+.8,1),pt(x+.8,0),pt(x,0)],'cbd7d6' if i%22 in (2,3,4,5) else tone)
            twig(pt(x,1),pt(x,0),.036,'c69b8a' if tone=='a74e42' else 'c5d1d2',4)
        face([pt(s*w*.5,0),pt(s*w*.5,-1),pt(s*w*.5,1)],'d2d2c9')
        b.part(0,z,w+.86,.098,h-.26,.26,'abafae')
        for x in np.linspace(-w*.5+.2,w*.5-.2,13):
            if abs(x)<3.2:continue
            b.part(x,s*(d*.5+.117),.23,.29,.015,h-.018,'b6bec0')
        for x in (-w*.3,w*.3):
            b.part(x,s*(d*.5+.197),4.37,.117,0,4.4,'5c7078')
            for j in range(17):b.part(x,s*(d*.5+.262),4.41,.13,j*.25,.037,'82969d')
    b.part(0,0,w+1.13,.28,h+1.701,.12,metal)
    return b
def refectory(uv,w,d,turn,title,front):
    b=Wing('Gallery',uv,w,d,3,turn,'Curtain','Flat',ivory,title,'canteen',4.35,ends='Stair')
    z=d/2
    # The dining hall has a covered loggia spanning two floors and an elevated trellis.
    for i in range(3):
        h=i*4.35
        b.part(0,z+2.12,w,4.45,h+4.09,.33,white if i<2 else 'bac8c3')
        if i==0: continue
        b.part(0,z+4.21,w,.11,h+1.19,.1,charcoal)
        for j in range(4):b.part(0,z+4.21,w,.057,h+.25+j*.19,.046,metal)
        for j in np.arange(-w*.5,w*.5,1.21):b.part(j,z+4.21,.09,.08,h+.12,1.16,metal)
    for i in range(-4,5):
        if i==0:continue
        p=b.p(w*.118*i,z+3.86)
        cyl(p,.259,0,15.76,'cdd6d4',10,.226)
        bound(p,.49,.49,b.a,15.76)
        b.part(w*.118*i,z+1.6,.31,6.7,15.52,.43,white)
    b.part(0,z+4.77,w+2.6,.27,15.44,1.21,'acbfc0')
    b.sign(title,0,z+4.946,16.1,.86,'9e3a26')
    # External ceremonial stair. The accessible entrance is through the central porch.
    x=-w*.304
    for j in range(21):b.part(x,z+4.67+j*.276,4.52,.28,0,4.17-j*.196,'b1674c')
    bound(b.p(x,z+7.54),4.53,5.83,b.a,4.19)
    for k in [-1,1]:
        p=b.p(x+2.19*k,z+4.42);q=b.p(x+2.19*k,z+10.32)
        twig((*p,5.31),(*q,1.),.062,metal)
        for j in range(10):cyl(b.p(x+2.19*k,z+4.42+.61*j),.053,4.29-.441*j,1.01,metal,6)
    plaza(b.p(0,z+6),w+1,12.9,b.a)
    if front:
        # Curved west end of Rongyuan hall, tangent to its straight galleries.
        left=b.p(-w*.5,0)
        def point(k,r=d*.5):return V(left,0,r,b.a+k*pi/36)
        fan=[point(j) for j in range(37)]
        g=Polygon(fan)
        keep.append(g.buffer(.96));built.append(g)
        data['blocks'].append([fan,'class'])
        data['sites'].append(['22_Bow',22,left,d/2,d,b.a,b.h,3])
        for i in range(36):
            p,q=fan[i],fan[i+1]
            barrier(p,q,.21,13.,1)
            side(p,q,0,13.,glazing[(i//2)%4])
            cyl(p,.18 if i%4==0 else .053,0,13.,white if i%4==0 else metal,8)
            for j in range(3):
                bar(p,q,.45,j*4.35,.46,ivory)
                bar(p,q,.14,j*4.35+2.92,.085,metal)
        slab(fan,13.,'a1adad')
        for i in range(36):bar(fan[i],fan[i+1],.64,12.67,.71,white)
    return b

def gym():
    # A waved membrane over a splayed clerestory. Functions also control the fascia, glazing and ribs.
    o=P(1060,917);a=NORTH+pi/2;w=68.;d=51.
    b=Wing('Arena',(1060,917),w,d,1,90,'','None','d9d7c9','体 育 馆','gym',4.89,ends='')
    # 4.9 m raised grandstand / multipurpose building base
    for k in (-1,1):
        for i in range(-6,7):
            if k==1 and abs(i)<1:continue
            b.part(i*5.1,k*(d*.5+.02),4.26,.22,0,3.73,'2a4651')
            for j in (-1,0,1):b.part(i*5.1+j*1.18,k*(d*.5+.161),.073,.066,.01,3.73,'708384')
    def height(x,z):return 22.4+1.44*sin(.109*x-.62)+.072*z+.00166*x*x+.65*cos(z*.075)
    def pt(x,z,offset=0):return (*b.p(x,z),height(x,z)+offset)
    for k in (-1,1):
        for end in [0,1]:
            count=41 if not end else 30
            def edge(u,t):
                x,z=(u*w,k*d*.5) if not end else (k*w*.5,u*d)
                return (x*(1-.069*t),z*(1-.054*t))
            def on(u,t,extra=0):
                x,z=edge(u,t);X,Z=edge(u,1)
                return (*b.p(x,z),4.802+(height(X,Z)-7.22)*t+extra)
            for j in range(count):
                s=j/count-.5;t=(j+1)/count-.5
                face([on(s,0),on(t,0),on(t,1.04),on(s,1.04)],glazing[(2*j+end)%5])
                twig(on(s,0),on(s,1.),.142,'b5b4ac',5)
                twig(on((s+t)*.5,0),on((s+t)*.5,1.),.043,'708083',4)
                for r in [.135,.92,.46 if j%2 else .71]:
                    twig(on(s,r),on(t,r),.133 if r==.92 else .083,'bcbcb1',4)
                if j%2:
                    twig(on(s,.026),on((s+t)*.5,.89),.071,'b1bbc0',4)
            xyz=[edge(k*.5,0) for k in [-1,1]]
            bar(b.p(*xyz[0]),b.p(*xyz[1]),1.37,4.53,.55,ivory)
    rx=39.7;rz=28.3
    for x in np.linspace(-rx,rx,45)[:-1]:
        for z in np.linspace(-rz,rz,19)[:-1]:
            X=x+rx/22;Z=z+rz/9
            face([pt(x,z),pt(x,Z),pt(X,Z),pt(X,z)],'c4cdce' if abs(z)>3.2 else 'a8bdc3')
            face([pt(x,z,-2.83),pt(X,z,-2.83),pt(X,Z,-2.83),pt(x,Z,-2.83)],'5a6670')
            twig(pt(x,z),pt(x,Z),.056,'e5e8e4',4)
    for k in (-1,1):
        for end in [0,1]:
            def ed(t,l):
                x,z=(t*rx,k*rz) if not end else (k*rx,t*rz)
                return pt(x*(1+l*.014),z*(1+l*.011),l)
            for j in range(-23,23):
                s=j/23;t=(j+1)/23
                face([ed(s,0),ed(t,0),ed(t,-2.83),ed(s,-2.83)],'cbc9c0' if j%2 else 'd2d1c8')
                twig(ed(s,0),ed(s,-2.83),.046,metal,4)
                for l in (-.21,-2.79):twig(ed(s,l),ed(t,l),.093,metal,4)
    for x in range(-30,31,5):
        for i in range(-5,5):
            p=pt(x,i*4.2,-3.23);q=pt(x,(i+1)*4.2,-3.23)
            t=pt(x,(i+.5)*4.2,-4.64)
            for one,two in [(p,t),(t,q),(p,q)]:twig(one,two,.089,'afb8bd',5)
            if i in (-4,2):b.part(x,(i+.5)*4.2,2.31,.84,t[2]-.13,.16,'fffce2')
        twig(pt(x,-21,-3.23),(*b.p(x,-d/2),4.78),.164,metal)
        twig(pt(x,21,-3.23),(*b.p(x,d/2),4.78),.164,metal)
    b.sign('体   育   馆',0,d*.5+.55,8.05,1.64)
    # glass letters at the lower edge of the outward-facing steel deck
    for k in (-1,1):
        for xx in [-.5,.5]:
            for i in range(14):
                b.part(k*(w/2+3.89),xx*(d-16)+i*.35,6.2,.365,0,.325+i*.31,'b4b4ad')
            bound(b.p(k*(w/2+3.89),xx*(d-16)+2.28),6.24,4.94,a,4.7)
    # Gym entrance hall has an indoor court with three-sided bleachers; court entrance stays clear.
    for i in range(47):b.part((i-23)*.78,0,.781,21.,-.018,.019,['dda86a','e3b375','e6b77b'][i%3])
    for xx in (-14.,0.,14.):b.part(xx,0,.105,15.,.003,.009,white)
    for zz in (-7.5,7.5):b.part(0,zz,28.,.116,.003,.009,white)
    geo(Point(o).buffer(1.875).boundary.buffer(.059),.014,ivory)
    for k in (-1,1):
        x=k*13.6
        cyl(b.p(x,0),.103,0,3.53,charcoal)
        b.part(x,0,.093,1.81,2.86,1.,ivory)
        geo(Point(b.p(x-.316*k,0)).buffer(.247).boundary.buffer(.024),3.04,'bf5132')
        bound(b.p(x,0),.19,.19,a,3.56)
        for j in range(5):
            z=k*(11.41+j*.83)
            for l in (-1,1):
                b.solid(l*10.45,z,15.44,.85,0,.22+j*.34,'c1bcb4')
                for col in range(22):
                    inst('Kit_Seat',b.p(l*(3.13+col*.69),z),j*.34+.22,a+(pi if k==1 else 0))
    plaza(o,82.,74.,a)
    for i,(u,wide) in enumerate([(1012,23.),(1058,12.)]):
        p=P(u,792);length=37.
        g=Polygon(rect(p,wide,length,NORTH))
        keep.append(g.buffer(2.8));save_geo("fields",g)
        box(p,wide+1.,length+1.,-.04,.24,'e1dac6',NORTH)
        slab(rect(p,wide,length,NORTH),.224,'369ec3')
        for k in range(1,int(wide/2.5)):
            x=k*2.5-wide*.5
            box(V(p,x,0,NORTH),.101,length,.224,.09,'fcf5be',NORTH)
        for k in (-1,1):
            for j in range(int(wide/2.5)):
                box(V(p,j*2.5-wide*.5+1.31,k*(length*.5+.2),NORTH),.54,.56,.12,.42,ivory,NORTH,'3690ae')
        bound(p,wide,length,NORTH,2.,0,2)
def tennis(b):
    # Two indoor courts with doubles alleys, service boxes and a real centre net.
    for k in [-1,1]:
        x=k*14.68
        b.part(x,0,28.86,26.97,-.02,.026,'438777')
        b.part(x,0,23.77,10.97,.007,.013,'48769b')
        for i in [-1,1]:
            b.part(x+i*11.885,0,.061,10.97,.02,.014,white)
            b.part(x+i*6.4,0,.06,8.23,.021,.013,white)
            b.part(x,i*5.485,23.77,.064,.021,.013,white)
            b.part(x,i*4.115,23.77,.058,.021,.013,white)
            p=b.p(x,i*6.17)
            cyl(p,.061,.012,1.16,'344f48',8);bound(p,.14,.14,b.a,1.224)
        b.part(x,0,12.81,.062,.02,.014,white)
        for i in np.arange(-6.1,6.15,.126):b.part(x,i,.018,.018,.013,.923,'45555b')
        for i in range(8):b.part(x,0,.023,12.34,.12+i*.116,.019,'415961')
        b.part(x,0,.038,12.34,.943,.072,ivory)
        bound(b.p(x,0),.12,12.34,b.a,1.021)
    for x in range(-28,29,4):
        for k in [-1,1]:
            twig((*b.p(x,k*14.4),11.94),(*b.p(x,0),13.55),.16,chalk,5)
            twig((*b.p(x,k*14.4),10.96),(*b.p(x,0),10.96),.115,metal,5)
            b.part(x,k*7.,1.41,.51,10.82,.242,'f9f9eb')
            for j in range(4):
                twig((*b.p(x,k*j*3.6),10.95),(*b.p(x,k*(j+.52)*3.6),13.47-j*.413),.079,metal,4)
