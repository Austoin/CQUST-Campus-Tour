"""Campus exterior pass. All positions use the same right-handed plan as campus.py."""
from campus import *
import campus as C
rnd=random.Random(220)
data['ramps']=[]
data['plantings']=[]
def leaf(o,r,y,h,c,n=7):
    low=[];midrow=[];caps=[]
    for j in range(n):
        k=2*pi*j/n;w=r*rnd.uniform(.88,1.1)
        low.append((*V(o,w*.64,0,k),y+h*.04))
        midrow.append((*V(o,w,0,k+.21),y+h*.47))
        caps.append((*V(o,w*.59,0,k+.34),y+h*rnd.uniform(.88,1.)))
    for row,top in [(low,midrow),(midrow,caps)]:
        for j in range(n):face([row[j],row[j-1],top[j-1],top[j]],c)
    face(caps[::-1],c)
def twig(p,q,r,c,n=6,r2=None):
    p=np.asarray(p,dtype=float);q=np.asarray(q,dtype=float)
    axis=q-p
    axis/=np.linalg.norm(axis)
    u=np.cross(axis,(0,0,1) if abs(axis[2])<.94 else (0,1,0))
    u/=np.linalg.norm(u);v=np.cross(axis,u)
    dirs=[u*cos(j*pi*2/n)+v*sin(j*pi*2/n) for j in range(n)]
    for j,d in enumerate(dirs):
        b=dirs[j-1]
        face([p+r*d,p+r*b,q+(r2 or r)*b,q+(r2 or r)*d],c)
def flowers(o,w,d,y,a,density=14):
    # Real raised beds with a layered groundcover and individual flower heads.
    box(o,w,d,y,.152,'566f39',a,'618049')
    for j in range(int(w*d*density)):
        p=V(o,rnd.uniform(-.49,.49)*w,rnd.uniform(-.47,.47)*d,a)
        radius=rnd.uniform(.066,.136)
        cyl(p,radius,y+.107,rnd.uniform(.105,.241),rnd.choice(['a4264e','e23245','df3953','ff6870','c02241','f58d79']),5,radius*.78)
def lamp(o,a):
    cyl(o,.14,.0,.37,'6d7372',8,.092);cyl(o,.061,.32,3.39,'65625d',8,.052)
    cyl(o,.26,3.66,.08,'534d47',8,.19)
    cyl(o,.185,3.74,.37,'ffebc5',8,.23)
    cyl(o,.32,4.10,.24,'465960',8,.06)
    bound(o,.18,.18,a,3.7)
    keep.append(Point(o).buffer(.4))

def south():
    group('South_Gate')
    o=P(732,1936);a=NORTH
    def at(x,y):return V(o,x,y,a)
    def block(x,y,w,d,h,t,c,top=None):box(at(x,y),w,d,h,t,c,a,top,True)
    plaza(o,43,22,a)
    plaza(at(-6.74,11),6.2,24,a)
    # The southern entrance has a freestanding golden name on pale stone.
    block(0,0,10.0,1.05,-.07,.40,'a88870')
    block(0,0,9.75,1.0,.26,1.67,'e0d6c6','f8eede')
    block(0,0,9.91,1.04,1.93,.085,'efe4d0')
    for i in range(-4,5):block(i*1.02,.502,.012,.008,.27,1.63,'bfb49f')
    for j,c in enumerate('重庆科技大学'):
        x=(j-2.5)*1.37
        sign(c,at(x+.027,.534),1.178,a,.976,'764222')
        sign(c,at(x,.561),1.22,a,.976,'efb63f')
    sign('重 庆 科 技 大 学',at(0,-.54),1.19,a+pi,.87,'ad7425')
    block(0,2.1,10.28,3.1,-.03,.095,'60804a','79a957')
    bound(at(0,1.15),10.18,5.04,a,2.)
    keep.append(Polygon(rect(at(0,1.),11.,6.25,a)))
    flowers(at(0,.989),9.93,.77,.091,a,24)
    for s in [-1,1]:
        block(s*4.94,.84,.43,5.78,0,.71,'634542','873c42')
        flowers(at(s*4.61,2.47),.58,2.31,.103,a,25)
        for j in range(3):
            p=at(s*(.63+j*1.41),1.71)
            cyl(p,.092,.07,.14,'434949');cyl(p,.095,.21,.04,'ffefac')
        # security kiosks and gate rails
        x=s*11.68
        block(x,0,3.35,4.26,-.04,.99,'ad947c')
        block(x,0,3.26,4.12,.95,1.98,'345866')
        block(x,0,3.55,4.45,2.67,.66,'e8deca')
        block(x,0,4.43,5.18,3.32,.18,'746655','acac9c')
        bound(at(x,0),3.44,4.3,a,3.42)
        for k in range(5):
            block(x+(k-2)*.81,0,.093,4.24,.94,1.82,'cabaa1')
            block(x,k-2,3.35,.07,1.02,1.62,'c6c1af')
        sign('南 门',at(x,2.245),2.98,a,.42,'87563f')
        for j in range(6):
            block(s*(12.8+j*2.32),0,.35,.50,-.04,2.36,'ddc8a6')
            for k in range(8):block(s*(13.+j*2.32+k*.29),0,.07,.09,.1,1.72,'455359')
        for h in [.21,1.62]:block(s*19.65,0,13.7,.13,h,.075,'48535a')
        bound(at(s*19.65,0),13.7,.26,a,2.)
        for d in [3.42,6.8,-3.9]:
            x=s*9.30
            cyl(at(x,d),.103,0,.78,'717775')
            cyl(at(x,d),.111,.56,.097,'e8ae52')
            bound(at(x,d),.19,.19,a,.82)
        for i in range(7):slab(rect(at(s*7.74,9+i*.64),4.73,.31,a),-.001,'fff4db')
        for j in range(8):
            p=at(s*11.28,-7-j*5.8)
            data['trees'].append([*p,6,.99+.025*j,.6*j])
            keep.append(Point(p).buffer(1.96))
        lamp(at(s*10.41,7.1),a)
    label=at(-7.18,19.8)
    data['gates'].append(['南门',*label,36])
    keep.append(Point(label).buffer(3.3))
    # The gate axis is a walkable avenue on both sides of the monument.
    for s in [-1,1]:
        path=[at(7.37*s,21.),at(7.37*s,-5),at(5.1*s,-14.),at(-1.2,-22),at(-7.59,-38.82)]
        g=LineString(path).buffer(2.64)
        paths[0].append(g);keep.append(g)
        data['paths'].append([path,5.28,0])

def sports(o,length,width,a,zone):
    group("Track_detail_"+str(zone))
    def at(x,z):return V(o,x,z,a)
    l=length*.67;w=width*.54;r=width/2
    for s in [-1,1]:
        # Uprights and actual net mesh behind each football goal.
        for i in range(16):
            z=(i/15-.5)*.32*w
            foot=at(s*(l/2+1.27),z)
            twig((*foot,0),(*at(s*l/2,z),2.06),.012,'d2ddce',4)
        for i in range(1,8):
            bar(at(s*(l/2+1.27*(1-i/8)),-.16*w),at(s*(l/2+1.27*(1-i/8)),.16*w),.024,.258*i,.018,'d2ddce')
        for z in [-.16*w,.16*w]:
            twig((*at(s*(l/2+1.27),z),0),(*at(s*l/2,z),2.06),.032,'f4edda')
        for x in (-.5,.5):
            p=at(l*x,s*w*.5)
            cyl(p,.020,0,.98,'faefc4',6)
            face([(*p,.91),(*p,1.18),(*V(p,.38,.13,a),1.07)],'e75748')
        for i in range(1,7):
            pos=at(s*(length*.127+.47*i),s*(r-.15-.77*i+.38))
            slab(rect(pos,.078,.70,a),.004,'ffefd2')
        # Canopied stands with colored seats.
    for j in range(4):
        for col in range(-21,22):
            if abs(col)%8==0:continue
            x=col*length*.0104
            z=-r-1.-j*.95
            tone=['376d8a','4689a0','679db0','ecdfc6'][(j+abs(col)//8)%4]
            box(at(x,z),.61,.53,.37+j*.4,.119,tone,a)
            box(at(x,z-.235),.61,.091,.44+j*.4,.43,tone,a)
            bound(at(x,z),.615,.54,a,.50,.37+j*.4)
    for i in range(-3,4):
        x=length*i*.066
        p=at(x,-r-4.1)
        cyl(p,.096,0,5.,'4a6065')
        twig((*p,3.82),(*at(x,-r-.33),4.73),.06,'e5e8d9')
        if i<3:
            p0=x;p1=x+length*.066
            face([(*at(p0,-r-4.52),5.),(*at(p0,-r-.19),4.75),(*at(p1,-r-.19),4.75),(*at(p1,-r-4.52),5.)],'eaf2e8' if i%2 else 'bfd8d8')
    sign('立 人 运 动 场' if zone==3 else '立 德 运 动 场',at(0,-r-.048),4.56,a,.41,'fdf4db')
    box(at(0,-r-.11),length*.397,.088,4.22,.58,'335764',a)
def hoops(o,w,d,a):
    for s in (-1,1):
        c=V(o,s*w*.444,0,a)
        rim=V(c,-s*.36,0,a)
        for j in range(20):
            p=V(rim,.23,0,j*pi/10)
            q=V(rim,.23,0,(j+1)*pi/10)
            bar(p,q,.032,2.91,.035,'e56a34')
            if j%2==0:
                for t in [-1,1]:
                    end=V(rim,.142,0,(j+t*2)*pi/10)
                    twig((*p,2.908),(*end,2.57),.008,'fff5e5',4)
        box(V(c,-s*.087,0,a),.024,1.41,2.95,.033,'b54036',a)
        box(V(c,-s*.087,0,a),.024,1.41,3.319,.033,'b54036',a)
        for z in [-.694,.694]:box(V(c,-s*.087,z,a),.024,.031,2.95,.395,'b54036',a)
        key=V(o,s*w*.225,0,a)
        geo(Point(key).buffer(d*.122).exterior.buffer(.038),-.002,'fff7df')
        for z in [-.122,.122]:slab(rect(V(o,s*w*.32,d*z,a),w*.19,.091,a),-.002,'fff7df')
        slab(rect(key,.091,d*.244,a),-.002,'fff7df')

def waterside():
    group('Water_garden')
    # Clusters of willow leaves, cattails, boulders and floating lotus pads.
    for ln in sh.get_parts(water.boundary.difference(bridges.buffer(2.45))):
        for n in np.arange(.83,ln.length-.57,4.91):
            p=ln.interpolate(n).coords[0]
            q=ln.interpolate(n+.4).coords[0];a=angle(p,q)
            side=1 if water.contains(Point(V(p,0,.28,a))) else -1
            if rnd.random()<.25:
                for j in range(3):
                    x=V(p,rnd.uniform(-1.4,1.4),rnd.uniform(.19,.66)*side,a)
                    leaf(x,rnd.uniform(.23,.56),-.13,rnd.uniform(.32,.59),rnd.choice(['ab9d87','8d8d78','9ba090']))
            elif rnd.random()<.58:
                for j in range(14):
                    x=V(p,rnd.uniform(-1.15,1.15),rnd.uniform(.27,.92)*side,a)
                    k=rnd.random()*6.28
                    face([(*V(x,.045,0,k),-.022),(*V(x,-.045,0,k),-.022),(*V(x,.19,.09,k),rnd.uniform(.32,.88))],rnd.choice(['acbf55','819b47','497646']))
            else:
                for j in range(11):
                    x=V(p,rnd.uniform(-1.92,1.92),rnd.uniform(.44,3.26)*side,a)
                    if not water.contains(Point(x)) or bridges.distance(Point(x))<.3:continue
                    r=rnd.uniform(.09,.23)
                    slab([V(x,r,0,k*pi/4) for k in range(8)],-.005+.001*(j%4),rnd.choice(['588752','64995c','95ae58']))
                    if j%4==1:
                        cyl(x,.042,.01,.105,'e99ca3',7,.084)
                        cyl(x,.061,.11,.039,'ffe2c7',7,.022)
    group('Tonghui_inlays')
    for i,ln in enumerate([LineString(data['paths'][0][0]),LineString(data['paths'][1][0])]):
        for n in np.arange(0.,ln.length-.09,.47):
            p=ln.interpolate(n).coords[0]
            if bridges.contains(Point(p)):
                a=angle(p,ln.interpolate(n+.075).coords[0])
                slab(rect(p,.019,4.04 if i==0 else 3.41,a),-.0035,'976241')
    for j in [-1,1]:
        for u,v in [(789,1163),(917,1351)]:
            p=V(P(u,v),j*1.88,0,.035)
            cyl(p,.154,0,1.26,'833d2e')
            cyl(p,.227,1.26,.089,'d6ab6a')
            cyl(p,.161,1.35,.316,'fff0ba')
            cyl(p,.32,1.663,.19,'434852',6,.04)
    group('Island_pavilion')
    p=P(1062,1302)
    for j in range(6):
        t=j*pi/3
        a=V(p,2.75,0,t);b=V(p,2.75,0,t+pi/3)
        cyl(a,.272,-.035,.32,'94897d',8,.235)
        cyl(a,.276,2.69,.27,'925237',8,.34)
        for y in (2.52,2.77,2.96):bar(a,b,.17,y,.104,'dc9957' if y==2.77 else '713832')
        twig((*V(p,4.05,0,t),3.32),(*V(p,.46,0,t),5.38),.08,'536978')
        q=V(p,3.76,0,t)
        cyl(q,.17,2.36,.51,'d73e37',9,.19)
        for y in (2.29,2.88):cyl(q,.137,y,.076,'d5a040')
        cyl(q,.024,2.08,.24,'e29d46',5)
    for pt,txt,a in [((920,1366),'通 惠 桥',.035),((1060,1314),'湖 心 岛',.3),((553,1631),'毓 秀 湖',.62),((1019,1051),'灵 秀 湖',3.76)]:
        p=P(*pt)
        if water.contains(Point(p)) or bridges.distance(Point(p))<.48:continue
        box(p,1.8,.35,-.06,1.15,'aa9780',a,'dcbe95')
        sign(txt,V(p,0,.191,a),.71,a,.35,'743834')
        bound(p,1.83,.37,a,1.1)
        keep.append(Point(p).buffer(1.4))
def willows():
    group('Tree_7')
    for j in range(5):
        t=j*1.257
        dest=V((0,0),1.58,0,t)
        twig((0,0,1.9),(*dest,4.0),.094,'6f5841',5,.038)
        leaf(dest,1.52,3.73,1.64,rnd.choice(['6e9f56','84af5a']))
    cyl((0,0),.227,-.05,3.62,'655140',8,.115)
    leaf((0,0),1.87,4.13,2.06,'82a94a')
    for j in range(72):
        t=j*.483
        r=rnd.uniform(1.64,2.83)
        s=V((0,0),r*.55,0,t)
        d=V((0,0),r,0,t)
        e=V((0,0),r+.37,0,t)
        p=V((0,0),r+.26,0,t)
        c=rnd.choice(['497a48','678e40','85ac42','95b447','87a936'])
        hh=rnd.uniform(.71,2.43)
        rings=[(s,.024,4.96),(d,.105,4.37),(e,.072,hh+.68),(p,.007,hh)]
        for (p1,b1,y1),(p2,b2,y2) in zip(rings,rings[1:]):
            face([(*V(p1,0,b1,t),y1),(*V(p1,0,-b1,t),y1),(*V(p2,0,-b2,t),y2),(*V(p2,0,b2,t),y2)],c)
