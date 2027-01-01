"""Independent library module: metric coordinates, +z towards the forecourt.
2.55 m podium, seven storeys and the connected basement below campus grade.
"""
from campus import *
from details import leaf,twig,flowers
import campus as C
rnd=random.Random(195104)
BASE=2.55
HEIGHT=3.08
LOW=-1.50
LEVELS=['地下车库','借阅大厅','人文社科','文学艺术','自然科学','工程技术','电子阅览','自习研读']
COLORS=['30738a','974054','95624a','486f76','3e7089','426b57','525f87','87516a']
def at(x,z):return V(origin,x,z,angle0)
def part(x,z,w,d,y,h,t,top=None):box(at(x,z),w,d,y,h,t,angle0,top,True)
def wall(x,z,w,d,y,h,t,top=None):
    part(x,z,w,d,y,h,t,top)
    bound(at(x,z),w,d,angle0,h,y)
def tile(x,z,w,d,y,c):slab(rect(at(x,z),w,d,angle0),y,c)
def tag(txt,x,z,y,size,color='f5f1d9',turn=0,tilt=0,floor=-1):
    sign(txt,at(x,z),y,angle0+turn,size,color)
    data['signs'][-1]+=[tilt,floor]
def slope(x,z0,z1,w,y0,y1,c):
    face([(*at(x-w/2,z0),y0),(*at(x-w/2,z1),y1),(*at(x+w/2,z1),y1),(*at(x+w/2,z0),y0)],c)
def library(o,w,d,levels,a):
    global origin,angle0
    origin,angle0=o,a
    assert (w,d,levels)==(52,22,7)
    data['library']={'center':o,'angle':a,'half':[w/2,d/2],'heights':[LOW]+[BASE+i*HEIGHT for i in range(levels)],'names':LEVELS,'shelves':[],'ground':[]}
    # Cut the same T-shaped hole in both ground rendering and physics.
    pit=Polygon(rect(o,w,d,a)).union(Polygon(rect(at(14,-15.99),6,10.02,a)))
    C.pit=pit
    keep.append(pit.buffer(1.7))
    for l,r,b,t in [(-1420,1420,11,1420),(-1420,-26,-11,11),(26,1420,-11,11),(-1420,11,-21,-11),(17,1420,-21,-11),(-1420,1420,-1420,-21)]:
        data['library']['ground'].append([*at((l+r)*.5,(b+t)*.5),r-l,t-b])
    batches.pop('Grass')
    group('Grass')
    geo(Polygon(rect((0,0),3300,3300,0)).difference(pit),-.049,'8bb859')
    envelope()
    terrace()
    basement()
    for j in range(1,8):reading(j)
    for style in range(3):shelf(style)

def envelope():
    group('Library_Stone')
    y=BASE;top=y+7*HEIGHT
    # Central entry recessed under the upper four levels. Doorway at z=9.96.
    for s in [-1,1]:
        part(s*25.90,0,.20,22.,LOW,top-LOW,'e2ceae')
        bound(at(s*25.9,0),.22,22,angle0,top-LOW,LOW)
        part(s*15.5,10.9,21,.20,LOW,top-LOW,'d9c5a5')
        bound(at(s*15.5,10.9),21,.22,angle0,top-LOW,LOW)
        for j in range(5):
            x=s*(5.03+5.18*j)
            part(x,11.21,.36,.76,y,top-y,'f0dbb7','fff4e3')
            part(x,11.62,.18,.08,y,top-y,'e5d5ba')
        part(s*4.94,10.52,.40,2.25,y,3*HEIGHT,'f2dfbb')
        part(s*3.55,9.94,2.61,.22,y,2.59,'244555')
        bound(at(s*3.55,10.01),2.8,.36,angle0,2.75,y)
        for x in [2.28,3.18,4.12,4.75]:
            part(s*x,10.1,.11,.21,y,2.59,'e3d8c1')
        for x in [2.46,3.01]:part(s*x,10.24,.04,.04,y+.84,.58,'caa965')
        for z in [-10.8,-5.4,0,5.4,10.8]:
            part(s*26.07,z,.40,.34,y,top-y,'efe2c9')
    part(0,-10.9,52,.20,y-.20,top-y+.20,'deceb6')
    bound(at(0,-10.9),52,.22,angle0,top-y+.2,y-.2)
    part(0,9.95,9.6,.18,y+2.52,3*HEIGHT-2.52,'567481')
    part(0,10.86,10,.22,y+3*HEIGHT,4*HEIGHT,'638493')
    bound(at(0,10.),10,.3,angle0,top-y-2.52,y+2.52)
    for j in range(7):
        base=y+j*HEIGHT
        group('Library_Stone')
        for s in [-1,1]:
            part(s*15.57,11.25,21.1,1.02,base-.18,.42,'e1c9a8','fff1d0')
            part(s*15.57,11.61,21.22,.59,base+.27,.103,'c7ad8d','fff1ca')
            part(s*26.04,0,.81,22.7,base-.12,.44,'e1cba9','f7ead5')
            part(s*15.58,11.06,20.44,.16,base+2.58,.25,'b7a58c')
            part(s*15.58,11.26,20.94,.6,base+2.79,.13,'fbeaca')
        part(0,-11.06,52,.61,base-.16,.45,'f1e4ce')
        if j>=3:part(0,11.16,10.,.66,base-.10,.27,'eeceab')
        group('Library_Window')
        for s in [-1,1]:
            for j2 in range(4):
                x=s*(7.62+j2*5.18)
                part(x,11.029,5.01,.035,base+.36,2.22,rnd.choice(['28495c','356272','36596a','2c4b5a']))
                part(x,11.088,4.94,.032,base+2.06,.072,'193949')
                part(x,11.089,4.94,.035,base+.49,.038,'73959c')
                # Thin vertical bronze sun fins and deeper piers between bays.
                for q in range(1,10):
                    xp=x+(q-5)*.51
                    part(xp,11.142,.048,.21,base+.35,2.37,'769196')
                    part(xp,11.32,.080,.19,base+.36,2.36,'cdbba2' if j2!=0 or q%2==0 else '90816f')
            part(s*26.018,0,.035,21.16,base+.4,2.13,'507884')
            for k in range(-14,15):
                part(s*26.116,k*.727,.28,.088,base+.33,2.28,'cebfa7')
        part(0,-11.016,51.1,.03,base+.4,2.17,'3f6477')
        for k in range(-24,25):
            part(k*1.04,-11.14,.10,.35,base+.37,2.26,'e3d5bc')
        if j>=3:
            part(0,11.005,9.73,.04,base+.21,2.72,('78919b','658796','547685','35647b')[j-3])
            for k in range(-7,8):
                part(k*.621,11.076,.042,.114,base+.18,2.81,'3f5664')
            for v in [.4,1.53,2.76]:part(0,11.087,9.64,.08,base+v,.058,'3a505e')
    group('Library_Entrance')
    for j in range(-6,7):part(j*.727,10.076,.043,.068,y+2.54,6.35,'3a535a')
    for v in [2.49,3.12,4.82,6.38,8.04]:
        part(0,10.09,9.51,.1,y+v,.069,'394e5c')
    part(0,10.46,9.68,1.31,y+8.42,.61,'213a4b')
    part(0,10.97,10.12,1.56,y+8.89,.29,'efdabf')
    part(0,10.28,5.65,.37,y+5.54,.88,'263c52')
    part(0,10.72,6.04,1.38,y+6.47,.13,'a7967e','e3d7bc')
    part(0,10.57,9.31,1.21,y+2.40,.19,'b3a286','e8d9bf')
    part(0,11.13,9.14,.116,y+2.58,.58,'b52129')
    tag('图   书   馆',0,10.243,y+3.94,.99,'ffcf48')
    tag('重 庆 科 技 大 学     ·     欢 迎 来 到 图 书 馆',0,11.218,y+2.88,.274,'ffeb87')
    for j in [-1,1]:
        part(j*2.2,10.51,.16,1.1,y,2.35,'829698')
        part(j*2.2,11.084,.088,.05,y,.99,'e2bc73')
    group('Library_Roof')
    part(0,0,53.18,23.49,top-.28,.36,'e3d0b5','d5cfbf')
    for j in [-1,1]:
        part(0,j*11.59,53,.21,top+.08,.39,'f4ead6')
        part(j*26.38,0,.22,23.,top+.08,.4,'edddc7')
    part(0,-3.,13.6,9.,top+.08,.81,'cdbeaa','92adb4')
    for j in range(-5,6):part(j*1.19,-3.,.103,9.,top+.89,.091,'eae7d9')
    for j in [-1,1]:
        for i in range(5):
            x=j*(11.1+i*2.36)
            part(x,-6.,1.95,2.7,top+.08,.75,'bab7a9','eee9d7')
            cyl(at(x,-6.),.78,top+.83,.11,'616d71',16)
            cyl(at(x,-6.),.24,top+.94,.035,'afb8b5',8)


def terrace():
    group('Library_Plaza')
    plaza(at(0,25),53,28,angle0)
    plaza(at(0,45.1),29.2,13.6,angle0)
    keep.append(Polygon(rect(at(0,47.5),36.,23.,angle0)))
    wall(0,12.25,10.15,2.5,-.06,BASE+.06,'998876','d8cdbb')
    # Three tracks climb the stone steps. Keep the central aisle smooth.
    data['ramps'].append([*at(0,17.5),10.22,8.,angle0,BASE+.025,-.025])
    slope(0,13.49,21.5,3.36,BASE+.01,-.006,'cdbca2')
    for i in range(19):
        z=13.50+8*(i+.5)/19
        y=BASE-(BASE+.025)*(i+.5)/19
        for s in [-1,1]:
            part(s*3.405,z,3.45,8/19,-.065,y+.065,'ab9581','e7d8bd')
        if i%3==1:slope(0,z,z+.046,3.36,y+.011,y-.003,'99846e')
    for s in [-1,1]:
        for z,d in [(14.98,2.44),(18.39,2.61)]:
            y=BASE-(BASE+.025)*(z-13.5)/8
            for j in range(6):
                dz=(j-2.5)*d/6;ht=y-dz*(BASE+.025)/8
                part(s*1.9,z+dz,.78,d/6,ht-.12,.46,'887b68','bdb399')
                leaf(at(s*1.9,z+dz),.43,ht+.22,.63,rnd.choice(['346242','4a7541','557b40']))
            bound(at(s*1.9,z),.8,d,angle0,1.64,y-.57)
        x=s*15.59
        # Raised sloped banks with upright projected motto on the turf surface.
        slope(x,11.,21.55,20.92,BASE+.05,.11,'5f913c')
        for xx in [x-10.46,x+10.46]:
            face([(*at(xx,11.),-.055),(*at(xx,11.),BASE+.05),(*at(xx,21.55),.11),(*at(xx,21.55),-.055)],'958977')
        part(x,21.55,20.94,.16,-.06,.22,'b9ac91')
        bound(at(x,16.26),20.93,10.56,angle0,2.79,-.025,2)
        for k in range(41):
            leaf(at(x-10+k*.50,11.75),.51,BASE-.21,.62,rnd.choice(['49743b','43723e','649146']))
        text='厚德博学' if s==-1 else '砺志笃行'
        for j,ch in enumerate(text):
            tag(ch,x+(j-1.5)*4.47,16.27,1.426,3.67,'20392c',tilt=-atan2(10.55,BASE-.06))
        flowers(at(x,21.39),20.6,.44,.126,angle0,11)
        for k in range(1050):
            xx=x+rnd.uniform(-10.3,10.3);z=rnd.uniform(11.2,21.23)
            y=BASE+.05-(z-11)*(BASE-.06)/10.55
            slope(xx,z,z+.07,.085,y+.009,y-.007,rnd.choice(['719244','507e38','75964b']))
        pool=at(s*12.84,29.62)
        group('Library_water')
        slab(rect(pool,16.51,9.9,angle0),.075,'4e8584')
        group('Library_Plaza')
        bound(pool,16.86,10.28,angle0,.28,-.025,2)
        for j in [-1,1]:
            part(s*12.84,29.62+j*5.08,17.13,.32,-.042,.222,'655e58','c6bcad')
            part(s*12.84+j*8.40,29.62,.34,9.91,-.043,.223,'655e58','d7cbbc')
        for z in [23.18,29.,35.77]:
            p=at(s*23.45,z)
            data['trees'].append([*p,1,.76,rnd.random()*6])
            keep.append(Point(p).buffer(1.92))
            part(s*23.45,z,2.33,2.32,-.049,.195,'b8ad96','78904c')
            for j in range(10):leaf(V(p,.77,0,j*.628),.42,.15,.48,rnd.choice(['5b8244','708e48']))
        for j in range(5):
            x=s*(6.6+3.1*j)
            leaf(at(x,36.46),.72,.04,.65,'688544')
            for k in range(10):
                leaf(V(at(x,36.46),.35,0,k*.628),.24,.22,.66,rnd.choice(['365f45','608346','4f7846']))
        tile(s*13.02,36.43,16.9,2.73,-.008,'8ba254')
        tile(s*3.11,35.7,.135,28.36,-.006,'596669')
    # Checker accents, low flower island and a link to the pedestrian route.
    tile(0,35.70,6.09,28.34,-.012,'aa9b8b')
    for i in range(26):
        for j in range(7):
            if (j*3+i*2)%7 in (0,2):
                tile((j-3)*.86,22.2+i*1.09,.34,.44,-.004,'f5e7cc')
    for i in range(27):
        tile(0,21.91+i*1.06,6.24,.022,-.006,'968c7f')
    # The axial path stays free for map arrivals and walk-in tests.
    for s in [-1,1]:
        cyl(at(s*1.91,24.05),.69,-.04,.23,'baa88d',18)
        for j in range(26):
            p=V(at(s*1.91,24.05),rnd.uniform(.03,.61),0,j*2.4)
            cyl(p,.15,.17,.2,'49723a',6,.11)
            cyl(p,.118,.35,.109,rnd.choice(['e3ab37','ec4160','fbcb63','f57b68']),7,.072)
        bound(at(s*1.91,24.05),1.27,1.32,angle0,.41,0,2)


def lift(level,y,headroom):
    color=COLORS[level]
    name=str(level)+'F' if level else 'B1'
    wall(0,-9.35,6.08,2.65,y,headroom,'e4ded0')
    part(0,-7.987,6.09,.105,y+.078,headroom-.1,color)
    for s in [-1,1]:
        x=s*1.41
        part(x,-7.90,1.99,.16,y,2.35,'243948')
        for t in [-1,1]:
            part(x+t*.44,-7.793,.86,.068,y+.02,2.191,'97a8ae' if t==1 else 'acb8bb')
            part(x+t*.81,-7.747,.026,.035,y+.04,2.12,'d4d3c8')
        part(x,-7.77,.49,.093,y+2.39,.218,'263843')
        tag(name,x,-7.7,y+2.4,.137,'f7b65c',floor=level)
    part(0,-7.9,.24,.15,y+.89,.49,'142d37')
    for j in [1,2]:part(0,-7.81,.109,.068,y+.87+j*.15,.057,'f2c16b')
    for s in [-1,1]:
        tag(name,s*2.73,-7.898,y+1.76,.299,floor=level)
    tag('电 梯',0,-7.85,y+1.71,.14,floor=level)
    part(0,-3.56,3.8,.14,y+2.31,.395,color)
    tag(name+'    '+LEVELS[level]+'     ↑   电 梯',0,-3.46,y+2.511,.197,floor=level)
    tag(name+'    '+LEVELS[level]+'     ↑   出 口' if level==1 else name+'    '+LEVELS[level],0,-3.66,y+2.51,.20,turn=pi,floor=level)
    for x in [-1.69,1.69]:part(x,-3.56,.042,.042,y+2.695,headroom-2.68,'465660')

def shelf(style):
    """One linked double-sided 1.8 m two-bay unit. Each book has a spine,
    shoulder, page block and a call-number label at a common shelf datum."""
    group('LibShelf_'+str(style))
    metal=['546b79','536a78','5b7480'][style]
    paper=['f1eee0','fbf1dd','efe4cb','ede8d8','f7f5eb','e9e0d2','f6f4dc','f5f5f0',
           'e99650','d84939','d79986','8ebec0','3791bd','587fa0','3b536d','f1c963','719686']
    def block(x,z,w,d,y,h,c,top=None):box((x,z),w,d,y,h,c,0,top,True)
    block(0,0,1.83,.562,0,.11,'475b65')
    block(0,0,1.81,.045,.086,2.057,'31404c')
    for x in [-.898,0,.898]:
        block(x,0,.049,.586,.095,2.117,metal)
        for s in [-1,1]:block(x,.299*s,.052,.019,.096,2.1,'78929e')
    for i in range(7):
        y=.113+i*.344
        block(0,0,1.825,.586,y,.032,metal,'788d98')
        if i==6:break
        for s in [-1,1]:
            for b in [-1,1]:
                x=b*.452-.411
                limit=x+.811
                repeat=0
                while x<limit-.022:
                    if repeat<=0:
                        color=rnd.choice(paper[:8] if rnd.random()<.29 else paper)
                        h=rnd.uniform(.209,.304)
                        repeat=rnd.choice([1,1,1,1,2,3,5])
                        w=rnd.uniform(.017,.049)
                    repeat-=1
                    w=min(limit-x,w)
                    z=s*rnd.uniform(.216,.271)
                    bottom=y+.032
                    # Different depths give real parallax along the aisle.
                    side((x,z),(x+w,z),bottom,bottom+h,color)
                    side((x,z),(x,.019*s),bottom,bottom+h,'ccc4af')
                    side((x+w,z),(x+w,.019*s),bottom,bottom+h,'e2dccb')
                    slab([(x,z),(x+w,z),(x+w,.02*s),(x,.02*s)],bottom+h,'f0e6d5')
                    def mark(yy,hh,col,frac):
                        side((x+w*(.5-frac/2),z+s*.002),(x+w*(.5+frac/2),z+s*.002),bottom+yy,bottom+yy+hh,col)
                    mark(.035,.030,'f4f0e2',.95)
                    mark(.044,.005,'494e55',.71)
                    ink='6a726f' if color in paper[:8] else 'f2e9d5'
                    for j in range(rnd.randint(2,5)):
                        mark(.087+j*.018,.013,ink,rnd.uniform(.16,.53))
                    if rnd.random()<.23:mark(.17,.019,rnd.choice(['bb4f40','294d67','daa542']),.91)
                    mark(h-.031,.011,rnd.choice(['9c463a','4b7181','daad38','d2bd98']),.75)
                    x+=w+rnd.uniform(.001,.004)
    for s in [-1,1]:
        block(.935*s,0,.053,.578,.012,2.188,'415460')
        block(.971*s,0,.027,.48,1.476,.242,'233541')
        block(.99*s,0,.013,.423,1.506,.181,'ecece2')
        if s<0:
            for j in range(3):block(.999*s,-.057,.006,.202,1.554+.031*j,.009,'506379')
        block(s*.998,.151,.008,.036,1.505,.18,['cf8b50','7f9ea0','a4544b'][style])

def reading(level):
    level_y=BASE+(level-1)*HEIGHT
    y=level_y
    hue=COLORS[level]
    group('Library_Slab_'+str(level))
    # Storey slabs continue under the entry landing. Suspended panels below.
    if level==1:wall(0,0,51.96,22.,y-.146,.146,'d5c8b4','d9cdbc')
    else:
        wall(0,-.59,51.96,20.81,y-.146,.146,'d5c8b4','d9cdbc')
        for s in [-1,1]:
            wall(s*15.49,10.4075,20.98,1.185,y-.146,.146,'d5c8b4','d9cdbc')
    group('Library_F'+str(level)+'_Carpet')
    tile(0,-.54,51.63,20.46,y+.004,'c1b9ab')
    for s in [-1,1]:tile(15.404*s,10.216,20.812,1.052,y+.004,'c1b9ab')
    tile(0,.67,6.33,17.8,y+.007,'e1d8c7')
    group('Library_F'+str(level)+'_Ceiling')
    ceil_y=y+HEIGHT-.224
    tile(0,-.544,51.78,20.65,ceil_y,'d6d6d0')
    for s in [-1,1]:tile(15.43*s,10.27,20.86,1.0,ceil_y,'d6d6d0')
    for j in range(-25,26):tile(j*1.008,-.53,.018,20.54,ceil_y-.006,'8d9596')
    for j in range(-11,11):tile(0,j*.918,51.72,.018,ceil_y-.008,'a1a5a1')
    for s in [-1,1]:
        for x in [3.22,12.15,21.22]:
            part(s*x,-.54,.27,20.61,ceil_y-.205,.221,'9ca3a6')
            for z in [-6.42,3.69]:
                if x==12.15:continue
                wall(s*x,z,.42,.42,y,HEIGHT-.423,'e2ded0')
                part(s*x,z,.43,.43,y,.17,'63727a')
                part(s*x,z,.428,.43,y+1.57,.32,hue)
                tag(str(level)+'F',s*x,z+.226,y+1.743,.148,floor=level)
    for x in range(-24,25,3):
        for z in [-9,-5,-1,3,7,10]:
            xx=(x+.5)*1.008;zz=(z-.5)*.918
            part(xx,zz,.94,.56,ceil_y-.038,.039,'a3aaac')
            for k in [-1,0,1]:tile(xx,zz+k*.164,.872,.10,ceil_y-.047,'fffef5')
    group('Library_F'+str(level)+'_Room')
    lift(level,y,HEIGHT-.22)
    # Interior perimeter spandrels, blinds and shaded window lights.
    for s in [-1,1]:
        for j in range(2):
            z=(10.737 if j else -10.737)
            x=s*15.39 if j else s*12.84
            w=20.68 if j else 25.71
            part(x,z,w,.104,y,2.834,'e7e3d9')
            part(x,z+(.08 if not j else -.08),w-.53,.056,y+.73,1.81,'b5cfd5')
            for k in range(1,round(w)):
                part(x+k-w/2,z+(.11 if not j else -.11),.048,.12,y+.71,1.87,'657984')
            part(x,z+(.12 if not j else -.12),w-.31,.247,y+.681,.061,'8e8f8a')
        part(s*25.73,0,.09,21.49,y,2.856,'eee8d8')
        part(s*25.65,0,.061,18.87,y+.75,1.73,'bdced1')
        for z in range(-9,10):
            part(s*25.59,z,.1,.067,y+.69,1.85,'617680')
    if level>1:
        wall(0,9.797,10.3,.17,y,2.856,'e8dfcd')
        part(0,9.664,9.41,.065,y+.812,1.41,hue)
        tag('%dF    %s'%(level,LEVELS[level]),0,9.61,y+1.57,.55,turn=pi,floor=level)
    else:
        # Lateral staffed desks keep the sightline from the entrance to the lifts open.
        for s in [-1,1]:
            x=s*5.26
            wall(x,4.46,4.13,.85,y,.96,'a57551','e6c398')
            part(x,4.46,4.28,.96,y+.96,.073,'f2e8d8')
            part(x,4.91,3.95,.059,y+.28,.528,hue)
            tag('咨 询 服 务' if s<0 else '借 还 书',x,4.954,y+.54,.28,floor=level)
            for t in [-1,1]:
                part(x+t,4.36,.052,.09,y+1.03,.22,'46525b')
                part(x+t,4.36,.53,.068,y+1.21,.325,'3f4d56')
                part(x+t,4.317,.48,.024,y+1.23,.276,'a9d4e4')
        for s in [-1,1]:
            wall(s*1.36,7.89,.13,.73,y,1.19,'8a9a9e','49b99e')
            part(s*1.36,7.882,.088,.55,y+1.189,.032,'4ccb97')
    for s in [-1,1]:
        n=[0,5,8,8,8,8,4,3][level]
        for j in range(n):
            x=s*(21.22-2.15*j)
            for z in [-4.74,2.21]:
                if level==1 and z>0 and j==4:continue
                for k in [-1,0,1]:
                    cen=at(x,z+k*1.933)
                    data['library']['shelves'].append([*cen,y,angle0+pi/2,(j+k+level+s)%3,level])
                bound(at(x,z),.63,5.81,angle0,2.215,y)
                tag('%s %02d'%('A' if s<0 else 'B',j+1),x+.035,z+2.942,y+1.60,.076,'303d46',floor=level)
                for v in range(4):
                    tile(x,z,1.15-v*.155,6.10-v*.063,y+.008+v*.0015,('b8b0a3','afa799','a49c90','90877c')[v])
        # A row of writing tables at the windows and an expanded digital room on 6F.
        desks=[(s*t,7.97) for t in [7.6,11.8,16.,20.2,23.7]]
        if level in (6,7):desks.extend((s*t,z) for t in [5.83,10.03]+([13.95] if level==7 else []) for z in [-5.65,-1.15,3.34])
        for x,z in desks:
            bound(at(x,z),2.57,2.32,angle0,1.11,y)
            part(x,z,2.68,1.16,y+.72,.073,'ad7846','e2bc84')
            for t in [-1,1]:
                part(x+t*1.11,z,.082,1.04,y,.718,'4b6269')
                for k in [-1,1]:
                    dx=x+t*.674;dz=z+k*.93
                    part(dx,dz,.07,.07,y,.431,'455b63')
                    part(dx,dz,.48,.48,y+.418,.081,hue)
                    part(dx,dz+k*.22,.47,.065,y+.476,.413,hue)
                    part(dx,dz,.45,.423,y+.015,.03,'58636a')
                    if level==6:
                        part(dx,z+k*.132,.059,.07,y+.789,.211,'374351')
                        part(dx,z+k*.132,.571,.072,y+.96,.354,'31444d')
                        part(dx,z+k*.18,.529,.028,y+.983,.302,'649fb7')
                        part(dx,z+k*.43,.434,.155,y+.797,.02,'465762')
                    else:
                        part(dx,z+k*.321,.272,.225,y+.796,.035,rnd.choice(['bb5d42','4f7586','efecdb','ba995d']))
            part(x,z,2.61,.046,y+.791,.281,'f1e0c6')
        for z in [-6.,.13,4.58]:
            x=s*24.5
            cyl(at(x,z),.29,y,.54,'b58f72',10,.38)
            for k in range(7):
                p=V(at(x,z),.174,0,k*.9)
                leaf(p,.235,y+.48,rnd.uniform(.68,1.15),rnd.choice(['416e4f','658651','567b59']))
            bound(at(x,z),.69,.69,angle0,1.1,y)


def basement():
    y=LOW
    group('Library_Drive')
    # Below-grade garage and real walkable ramp leading to the rear path.
    slope(14,-21.,-11.,6.04,-.024,y+.005,'6e7983')
    data['ramps'].append([*at(14,-16.),6.,10.,angle0,-.025-y,y])
    for j in range(22):
        z=-20.9+j*.45;h=-.018-(z+21)*1.475/10
        slope(14,z,z+.037,5.88,h,h-.005,'939fa4')
    for j in range(7):
        z=-20.49+j*1.34;h=-.014-(z+21)*1.475/10
        slope(14,z,z+.74,.104,h,h-.109,'f9cd67')
    for x in [10.943,17.057]:
        wall(x,-16,.33,10.04,y,.55-y,'adaca3','efe6d2')
        for j in range(9):part(x,-20.4+j*1.06,.368,.31,.55,.056,'e89c36')
    plaza(at(14,-24),7.6,7.5,angle0)
    wall(0,10.91,51.83,.17,y,BASE-.15-y,'998d78')
    wall(-7.5,-10.9,37.,.2,y,BASE-.15-y,'b6b6a9')
    wall(21.5,-10.9,9.,.2,y,BASE-.15-y,'b6b6a9')
    part(14,-10.91,6.01,.18,y+3.51,.393,'a9a895')
    part(14,-11.05,6.59,.46,y+2.86,.66,'22596b')
    tag('P    地下车库    B1',14,-11.328,y+3.203,.372,turn=pi)
    part(14,-11.27,5.98,.28,y+2.64,.18,'eeb543')
    bound(at(14,-11.09),6,.3,angle0,.95,y+2.63)
    for k in range(-5,6):part(14+k*.55,-11.424,.283,.04,y+2.65,.153,'222934')
    group('Library_B1_Parking')
    wall(0,0,52.,22.,y-.19,.19,'606871','758186')
    tile(0,0,51.7,21.73,y+.003,'697680')
    tile(0,0,51.6,21.68,BASE-.156,'adb0ac')
    lift(0,y,BASE-.14-y)
    for s in [-1,1]:
        part(0,s*10.713,51.36,.07,y+.731,.4,'1e7d96') if s>0 else part(-7.53,-10.72,36.48,.06,y+.731,.4,'1e7d96')
        part(s*25.75,0,.16,21.55,y,BASE-.17-y,'bcc4c4')
        part(s*25.62,0,.12,21.56,y+.731,.4,'1e7d96')
        tag('B1   地 下 车 库',s*25.548,0,y+1.72,.55,turn=s*pi/2,floor=0)
        tile(0,3.74*s,50.99,.094,y+.009,'ffe298')
        for z in [3.39,8.65]:
            part(0,z*s,51.52,.135,y+3.323,.13,'9f3b32')
            part(0,z*s+.331,51.52,.082,y+3.35,.081,'40687e')
        for k in range(-3,4):
            x=k*7.34
            if k==2 and s==-1:continue
            z=4.47*s
            wall(x,z,.57,.58,y,3.77,'d3d7d3')
            part(x,z,.583,.59,y+.08,.654,'35393f')
            for j in range(4):
                part(x,z,.59,.60,y+.13+j*.151,.067,'f1b445')
            part(x,z,.60,.617,y+.733,1.25,'237993')
            for turn in [0,pi]:tag('B1',x,z+.323*(1 if not turn else -1),y+1.64,.271,turn=turn,floor=0)
        for k in range(-8,9):
            x=k*2.65
            if s==-1 and (abs(k)<=1 or 4<=k<=6):continue
            z=7.29*s
            tile(x,z,2.61,4.95,y+.008,'53636d')
            for p in [-1,1]:
                tile(x+1.274*p,z,.061,4.95,y+.012,'ebe4cf')
                part(x+p*.71,9.25*s,.64,.22,y+.008,.113,'edb939')
            tile(x,4.85*s,2.6,.082,y+.013,'f3eedc')
            if k in [-7,-4,-1,2,6,8] or (s==-1 and k in [-6,3]):
                sedan(x,z,s,y)
        for x in range(-23,24,5):
            for z in [1.86*s,7.56*s]:
                part(x,z,1.7,.38,y+3.018,.12,'465563')
                tile(x,z,1.52,.26,y+3.011,'fffbdf')
                for xx in [-.65,.65]:part(x+xx,z,.03,.03,y+3.14,.75,'454953')
        for x in [-18,-9,9,18]:
            tile(x,s*1.74,1.85,.143,y+.014,'fbf4d1')
            slab([at(x+s*.81,s*1.74-.39),at(x+s*1.48,s*1.74),at(x+s*.81,s*1.74+.39)],y+.015,'fbf4d1')
    for i in range(-11,12):tile(i*2,0,1.21,.123,y+.009,'f1c35a')

def sedan(x,z,s,y):
    color=rnd.choice(['325571','c04b3c','ebece8','97a9ad','364552'])
    bound(at(x,z),1.86,4.37,angle0,1.475,y)
    part(x,z,1.80,4.16,y+.28,.60,color)
    part(x,z,1.821,4.21,y+.27,.16,'273a41')
    part(x,z,1.735,4.31,y+.446,.235,color)
    lo=rect(at(x,z),1.73,2.78,angle0)
    hi=rect(at(x,z+.17*s),1.505,1.61,angle0)
    for i in range(4):
        face([(*lo[i],y+.882),(*lo[i-1],y+.882),(*hi[i-1],y+1.495),(*hi[i],y+1.495)],'273d4f')
        twig((*lo[i],y+.853),(*hi[i],y+1.526),.051,color)
    part(x,z+.17*s,1.578,1.65,y+1.49,.089,color)
    for k in [-1,1]:
        part(x+k*.609,z-s*2.162,.471,.070,y+.551,.153,'ffedb7')
        part(x+k*.612,z+s*2.16,.458,.088,y+.547,.176,'c0372a')
        part(x+k*.866,z+.17*s,.093,.119,y+.864,.561,color)
        for v in [-1,1]:
            p=at(x+k*.927,z+v*1.378)
            twig((*at(x+k*.727,z+v*1.378),y+.337),(*p,y+.337),.336,'202b32',12)
            twig((*p,y+.337),(*at(x+k*.944,z+v*1.378),y+.337),.194,'b6c2c2',10)
            face([(*V(p,k*.024,.189*cos(i*pi/5),angle0),y+.337+.189*sin(i*pi/5)) for i in range(10)],'939fa7')
    part(x,z-s*2.165,.53,.08,y+.447,.16,'2d5f93')
