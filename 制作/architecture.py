"""Metre-scale building components, shared by the game and per-site Blender files.
All offsets are local to a wing. Positive local z is the main elevation.
"""
from campus import *
import campus as C
from details import twig,leaf
from math import degrees
data.update(kits=defaultdict(list),sites=[],halls=[],owners={},groups={},views={})
ivory='f1eee6';white='faf8f0';chalk='d6d6d0';sand='dbccb6';metal='88969a';charcoal='465761'
glazing=['3d6273','516f7d','37576a','537788','456b78','304d5b']
amber='de944c'
def district(n,title,uv,target,heading=0):
    C.zone=n
    data['groups'][str(n)]=title
    marker(n,title,uv,target,36+heading)
    group('B%02d_Ground'%n)
def nameplate(label,p,y,a,k,c='ffe8ab'):
    data['owners'][str(len(data['signs']))]=C.zone
    sign(label,p,y,a,k,c)
def inst(kit,p,y,a,sx=1.,sy=1.,sz=1.):
    data['kits'][kit].append([C.zone,*p,y,a,sx,sy,sz])

def prototypes():
    def panel(x,z,w,y,h,c):
        side((x+w/2,z),(x-w/2,z),y,y+h,c)
    def piece(x,z,w,d,y,h,c):
        box((x,z),w,d,y,h,c,0,None,True)
    for style in ['Class','Ribbon','Wall','Curtain','Fin','Loft','Tile','Frame','Stair','Residence','Lab','Pixel','Dark']:
        for v in range(3):
            group('Kit_'+style+str(v))
            blue=glazing[(v+2)%6]
            if style in ('Loft','Tile','Residence','Frame'):
                # Recessed windows, aluminium sliders, a projecting slab, railing and an AC condenser.
                panel(0,.012,3.46,.13,3.28,'989991')
                panel(.21,.032,2.34,.29,2.68,blue)
                panel(.86,.04,.89,.37,2.02,['657d85','b2ad9e','678289'][v])
                # Rain hood and return wall leave a real shadow line above the sliding window.
                piece(.0,.16,3.51,.33,3.39,.155,'8d948f')
                if style=='Residence' and v==0:
                    piece(.121,.087,.14,.157,.33,2.36,'dadfdb')
                for u in (-1.,-.19,.37,1.38):panel(u,.066,.063,.26,2.74,'c9d4cf')
                panel(.18,.069,2.43,2.44,.076,'ced2cb')
                piece(0,.46,3.61,1.04,0,.17,ivory if style!='Tile' else 'cfbca2')
                piece(-1.699,.39,.20,.85,.14,3.46,ivory)
                piece(0,.97,3.6,.075,1.255,.081,charcoal)
                piece(0,.963,3.6,.078,.29,.068,charcoal)
                for i in range(14):panel((i-6.5)*.246,.977,.038,.28,1.,'455963')
                panel(0,.984,3.47,.125,.34 if style!='Tile' else .54,('bf7357' if style=='Tile' else 'd3d4ce'))
                for x in (-1.41,-.31,.74,1.51):piece(x,.969,.047,.068,.19,1.139,'46575a')
                if v!=2 or style=='Frame':
                    piece(-1.12,.337,.795,.57,.195,.58,'e1e1d7')
                    for i in range(8):panel(-1.21,.629,.498,.238+i*.062,.037,'717d7f')
                    panel(-.828,.63,.08,.62,.046,'6d8d93')
                continue
            if style=='Pixel':
                for j in range(3):
                    panel((j-1)*1.2,.026,1.19,0,3.51,blue if (j+v)%3==0 or (j==1 and v==2) else ivory)
                    if (j+v)%3==0:
                        for i in range(6):panel((j-1)*1.2,.032,1.15,i*.077+.12,.034,metal)
                        panel((j-1)*1.2,.032,1.19,2.12,.05,metal)
                continue
            glass=style in ('Curtain','Stair','Dark','Fin')
            w={'Class':2.74,'Ribbon':3.48,'Wall':1.31,'Lab':2.95}.get(style,3.56)
            y=.96 if not glass else .04
            h=2.11 if not glass else 3.51
            if style=='Wall':h=1.79
            panel(0,.015,w+.13,y-.095,h+.19,'465963')
            panel(0,.027,w,y,h,blue if style!='Dark' else ['274554','2a424d','385561'][v])
            frame='94a9ab' if glass else 'd2d6cf'
            if style!='Wall' and v!=0:
                panel(.287*w,.031,w*.28,y+.063,h*(.47+.1*v),'6b858f' if v==1 else '4c6976')
            for j in range(1,4 if style!='Wall' else 2):
                panel(w*(j/4-.5) if style!='Wall' else 0,.045,.051,y,h,frame)
            panel(0,.048,w,y+.705*h,.065,frame)
            if style not in ('Wall','Pixel'):
                for side_id in (-1,1):piece(side_id*(w*.5-.012),.07,.062,.152,y-.02,h+.038,frame)
                piece(0,.099,w,.095,y+h-.042,.115,'647579')
                # A few open awning sashes. The two hinge points sit above the header.
                if v==1 and style!='Fin':
                    x=-w*.125
                    face([(x-w*.119,.068,y+h-.06),(x+w*.119,.068,y+h-.06),
                          (x+w*.119,.291,y+h*.708),(x-w*.119,.291,y+h*.708)],'496b74')
                    piece(x,.291,w*.26,.055,y+h*.708,.056,metal)
                    for i in (-1,1):
                        u=x+i*w*.12
                        twig((u,.068,y+h-.06),(u,.291,y+h*.708),.028,'b9c6c4',4)
            if glass:
                piece(-1.764,.065,.089,.146,0,3.60,'586872')
                panel(0,.046,3.6,.018,.39,'344d59')
                piece(0,.079,3.6,.17,.43,.077,metal)
                if style=='Fin':
                    for j in range(3):
                        box((j*.316-1.23,.255),.175,.52,.08,3.46,'bf7140' if v!=1 else 'de904b',.22)
            else:
                piece(0,.12,w+.31,.285,y-.13,.113,'c1beb4' if style!='Lab' else amber)
                piece(0,.097,w+.21,.203,y+h+.044,.081,'dedcd4')
                if style=='Lab':piece(-1.7,.122,.19,.26,.01,3.59,'ecaf69')
    group('Kit_HVAC')
    piece(0,0,1.59,1.48,0,.16,'606566')
    piece(0,0,1.35,1.22,.14,1.04,'b6bcba')
    cyl((0,0),.515,1.18,.076,'4d5b5d',14)
    for i in range(8):piece(0,(i-3.5)*.11,.81,.038,1.26,.025,'a3acab')
    for i in range(7):piece(0,0,1.368,1.239,.23+i*.119,.052,'687778')
    group('Kit_Cafe')
    cyl((0,0),.086,.01,.76,'525d60',8)
    cyl((0,0),.62,.73,.067,'dba475',14)
    for i in range(4):
        p=V((0,0),.79,0,i*pi/2)
        cyl(p,.048,.02,.42,'555e62',6)
        cyl(p,.233,.42,.075,'448386',10)
    group('Kit_Desk')
    for i in (-1,1):piece(i*.51,0,.053,.54,.021,.72,'585f65')
    piece(0,0,1.26,.51,.71,.07,'d6a675')
    piece(0,0,1.19,.45,.47,.06,'936946')
    piece(0,.46,1.12,.30,.434,.058,'b7835e')
    piece(0,.59,1.12,.068,.53,.21,'bb895b')
    for i in (-1,1):piece(i*.445,.47,.056,.074,.016,.55,'575c62')
    group('Kit_Seat')
    piece(0,0,.515,.445,.085,.123,'407e94')
    piece(0,-.194,.508,.084,.143,.375,'5096ac')
    group('Kit_Locker')
    piece(0,0,1.65,.55,.01,1.91,'c5cac4')
    for x in (-.6,-.2,.2,.6):
        for y in (.05,.97):
            panel(x,.281,.374,y,.88,'688b94')
            panel(x+.14,.287,.04,y+.34,.142,'dcd5b8')
            for j in range(3):panel(x,.293,.20,y+.68+j*.048,.016,'344857')

def walkbridge(p,q,y,width,tall,aura='dce0db'):
    a=angle(p,q);o=mid(p,q);span=distance(p,q)
    bar(p,q,width,y,.36,aura)
    for j in range(tall):
        h=y+j*3.68
        box(o,span,width-.32,h+.34,3.36,'395c6c',a)
        for k in (-1,1):
            for i in range(1,ceil(span/1.22)):
                box(V(o,i*1.22-span*.5,k*(width*.5-.11),a),.088,.115,h+.13,3.52,'b4bfbc',a)
        box(o,span,width,h+3.43,.36,aura,a)
    bound(o,span,width,a,tall*3.68,y)
def register(code,p,w,d,a,h,kind,levels,poly=None):
    g=Polygon(poly if poly else rect(p,w,d,a))
    data['blocks'].append([list(g.exterior.coords)[:-1],kind])
    keep.append(g.buffer(1.81));built.append(g)
    data['sites'].append([code,C.zone,p,w,d,a,h,levels])
    group('B'+code)
def comp(o,x,z,w,d,y,h,col,a=0):
    box(V(o,x,z,a),w,d,y,h,col,a,None,True)

class Wing:
    def __init__(self,code,uv,w,d,levels,turn=0,style='Class',roof='Flat',wall=ivory,
                 title='',use='',step=3.68,accent=None,back='',ends='Wall',entry=0,base=0):
        self.code='%02d_%s'%(C.zone,code)
        self.o=P(*uv);self.a=NORTH+radians(turn)
        self.w=w;self.d=d;self.n=levels;self.step=step;self.h=h=step*levels+base
        self.base=base;self.style=style;self.wall=wall
        self.accent=accent or ('c27648' if style in ('Tile','Lab') else 'c6b398')
        kind='tile' if roof=='Red' else ('slate' if roof=='Slate' else ('tall' if levels>8 else ('lab' if style in ['Lab','Fin'] else 'class')))
        register(self.code,self.o,w,d,self.a,h,kind,levels)
        self.tag=title;self.use=use
        self.door=entry
        if use:
            self.hall()
        elif base:
            self.solid(0,0,w,d,base,h-base,wall)
            for x in np.linspace(-w*.45,w*.45,max(2,round(w/7))):
                for j in (-1,1):self.solid(x,.346*j*d,.66,.66,0,base,chalk)
        else:self.solid(0,0,w,d,-.08,h+.08,wall)
        self.facade(style,0,use!='',entry)
        self.facade(back or style,1)
        if ends:self.facade(ends,2);self.facade(ends,3)
        if title:self.porch()
        if roof in ('Slate','Red'):self.gables(roof)
        elif roof!='None':self.roof(roof)
    def p(self,x,z):return V(self.o,x,z,self.a)
    def part(self,x,z,w,d,y,h,c,top=None):
        box(self.p(x,z),w,d,y,h,c,self.a,top,True)
    def solid(self,x,z,w,d,y,h,c):
        self.part(x,z,w,d,y,h,c)
        bound(self.p(x,z),w,d,self.a,h,y)
    def sign(self,s,x,z,y,k,c='f7e5b8'):
        nameplate(s,self.p(x,z),y,self.a,k,c)
    def facade(self,style,side_id,open_door=False,door=0):
        if not style:return
        a=self.a+[0,pi,-pi/2,pi/2][side_id]
        w,d=(self.w,self.d) if side_id<2 else (self.d,self.w)
        def at(x,z=0):return V(self.o,x,d/2+z,a)
        def piece(x,z,width,depth,y,h,t):box(at(x,z),width,depth,y,h,t,a,None,True)
        dorm=style in ('Residence','Tile','Frame','Loft')
        bays=max(1,round(w/(3.48 if dorm else 3.91)))
        wid=(w-.32)/bays
        # Vertical downpipes and brackets sit in front of the wall and behind the parapet coping.
        if side_id<2 and self.w>14:
            for s in (-1,1):
                p=at((w/2-.23)*s,.125)
                cyl(p,.068,self.base+.064,self.h-self.base+.21,'a7afb1',7)
                for k in range(self.n):
                    cyl(p,.087,self.base+.38+self.step*k,.088,'77888b',7)
        for j in range(self.n):
            y=self.base+j*self.step
            for i in range(bays):
                x=(i-(bays-1)*.5)*wid
                if j==0 and open_door and abs(x-door)<wid*.5+2.08:continue
                variant=style
                if dorm and j==0:variant='Class'
                if style=='Ribbon' and i in (0,bays-1):variant='Stair'
                v=(i*13+j*7+i*j*2+side_id)%3
                inst('Kit_'+variant+str(v),at(x),y,a,wid/3.6,self.step/3.6)
            if style not in ('Wall','Pixel'):
                piece(0,.125,w+.09,.29,y+self.step-.155,.157,white if style!='Dark' else metal)
                if style in ('Ribbon','Lab','Curtain','Fin'):
                    piece(0,.245,w+.265,.54,y+self.step-.27,.12,self.accent if style=='Lab' else 'c9ccca')
            if style in ('Tile','Residence','Loft') and j==1:
                piece(0,.63,w+.45,1.42,y-.35,.316,self.accent)
        if style in ('Class','Ribbon','Lab','Curtain','Fin'):
            for i in range(0,bays+1,3):
                x=(i-bays/2)*wid
                bot=self.base+(.0 if not (open_door and abs(x-door)<2.62) else self.step)
                piece(x,.146,.18,.35,bot,self.h-bot,white if style!='Lab' else sand)
        if style in ('Tile','Loft','Residence') and self.n>=5:
            for i in range(1,bays-1,4):
                x=(i+.5-.5*bays)*wid
                bot=self.step*1.8
                for j in (-1,1):
                    piece(x+j*wid*.94,1.05,.21,.38,bot,self.step*2.28,self.accent)
                for j in (0,2.18):
                    piece(x,1.05,wid*1.98,.39,bot+self.step*j,.27,self.accent)
        if style=='Frame':
            # Paired sun screens frame six high bays between the white end piers.
            interval=(w-9.26)/6.
            for i in range(6):
                x=(i-2.5)*interval
                level=self.h-self.step*(1.93 if i%2==0 else 1.04)
                for k in (-1,1):
                    xx=x+k*(interval*.5-.58)
                    piece(xx,1.08,.53,.46,.07,level-.08,'dc9658')
                    piece(xx+.17,1.31,.086,.08,.12,level-.22,'efaf72')
                    for n in range(1,11):
                        piece(xx,1.346,.47,.054,n*self.step,.048,'b17652')
                piece(x,1.09,interval-1.37,.43,level-self.step*.68,self.step*.86,'cc844d')
                for k in range(2):
                    ring=[]
                    for t in np.linspace(0,2*pi,29):
                        ring.append((*at(x+cos(t)*(1.37-k*.139),1.32+.019*k),level-.99+sin(t)*(1.37-k*.139)))
                    face(ring[:-1],['ecaf6c','3a3e40'][k])
                for l in range(-5,6):
                    length=2*sqrt(1.435-(l*.222)**2)
                    piece(x+l*.222,1.36,.033,.053,level-.99-.5*length,length,'938775')
                    piece(x,1.38,length,.056,level-.99+l*.222,.032,'aa9280')
    def porch(self):
        z=self.d*.5;x=self.door
        w=min(self.w*.82,8.9)
        for k in (-1,1):
            self.solid(x+k*(w*.5-.32),z+2.07,.37,.44,0,3.26,'c5b89f')
            self.part(x+k*2.07,z+.085,.16,.25,0,3.12,metal)
            if self.use:
                self.part(x+k*2.51,z+.126,.76,.12,.02,2.89,'426776')
                self.part(x+k*2.23,z+.247,.056,.06,.84,.70,'d4b779')
        if not self.use:self.part(x,z+.036,4.,.09,0,3.11,'3e5965')
        self.part(x,z+1.41,w+.19,3.03,2.98,.238,'bcc8c6',white)
        for i in range(-3,4):self.part(x+i*w/7,z+1.41,.083,3.19,2.945,.226,metal)
        self.part(x,z+2.93,w+.23,.16,3.075,.88,'864033' if C.zone in (2,5,6,7,8,10,11,21,24) else '2f515c')
        self.sign(self.tag,x,z+3.022,3.534,min(.552,(w-.62)/len(self.tag)))
        for side_id in [-1,1]:
            self.part(x+side_id*2.771,z+.29,.278,.19,.84,1.14,'bfad83')
            self.part(x+side_id*2.771,z+.401,.244,.043,1.04,.247,'305462')
            for h in (1.42,1.51,1.60,1.69):
                self.part(x+side_id*2.771,z+.404,.196,.035,h,.032,'5d5340')
            self.part(x+side_id*w*.39,z+1.64,.57,.29,2.911,.039,'fff6db')
        plaza(self.p(x,z+3.4),w+3.2,7.1,self.a)
        # Paved approach at each occupied bay, aligned with the road and trimmed when tessellated.
        road=unary_union(paths[0])
        end=self.p(x,z+5.2)
        for d0 in np.arange(4.,20.,.5):
            end=self.p(x,z+d0)
            if road.distance(Point(end))<1.2:break
        way=LineString([self.p(x,z+3.02),end]).buffer(1.85,cap_style='flat')
        keep.append(way.buffer(.53));plazas.append(way)
        save_geo('parks',way)
        keep.append(Polygon(rect(self.p(x,z+4.81),6.,10.5,self.a)))
    def roof(self,style):
        w,d,h=self.w,self.d,self.h
        self.part(0,0,w+.73,d+.74,h-.225,.32,chalk,'9e9e98')
        for j in (-1,1):
            self.part(0,j*d*.5,w+.24,.24,h+.05,.625,self.wall)
            self.part(j*w*.5,0,.245,d+.24,h+.05,.625,self.wall)
            self.part(0,j*d*.5,w+.37,.30,h+.666,.081,'adb5b2')
        if style=='Garden':
            self.part(0,0,w-.61,d-.69,h+.107,.127,'859943','99b057')
            self.part(0,.6,w-.82,1.45,h+.236,.072,'afaf9c')
            for xx in (-.28*w,.19*w):
                self.part(xx,0,1.38,d-.72,h+.24,.083,'b8b49c')
            for k in range(int(w/2.1)):
                leaf(self.p((k*.618%1-.5)*(w-3),(-1)**k*(2.61+.21*(k%3))),.645,h+.19,.64,'557940')
        if style=='Trellis':
            for j in (-1,1):
                self.part(0,j*(d*.5-.52),w+.09,.398,h+1.45,.39,chalk)
            for i in range(1,round(w/3)):
                x=i*3.-w*.5
                for k in (-1,1):self.part(x,k*(d*.5-.52),.27,.27,h+.074,1.51,ivory)
                self.part(x,0,.359,d-.54,h+1.47,.39,ivory)
        if style!='Bare' and w>11:
            x=-w*.33
            self.part(x,-.14*d,4.34,3.36,h+.09,2.15,'e5e1d5')
            self.part(x,-.14*d,4.67,3.73,h+2.21,.19,ivory,'b1b2aa')
            self.part(x,-.14*d+1.689,1.02,.061,h+.17,1.84,metal)
            for i in range(min(5,int(w/8))):inst('Kit_HVAC',self.p(w*.28-1.9*i,-d*.26),h+.248,self.a)

    def gables(self,style):
        w=self.w;d=self.d;h=self.h
        c='ac4c39' if style=='Red' else '465464'
        crest='d58467' if style=='Red' else '778795'
        self.part(0,0,w+.95,d+1.78,h-.25,.34,ivory)
        rise=min(3.1,d*.236)
        for s in [-1,1]:
            x=w*.5+.54;z=s*(d*.5+.92)
            def pt(u,v):return (*self.p(u,z*v),h+.045+rise*(1.-v))
            face([pt(-x,0),pt(-x,1),pt(x,1),pt(x,0)],c)
            face([pt(s*x,0),pt(s*x,-1),pt(s*x,1)],ivory)
            for k in range(1,9):
                u=k*.112
                self.part(0,z*u,w+1.115,.086,h+rise*(1.-u)+.046,.069,crest)
            for k in range(max(1,int(w/14))):
                u=((k+.5)/int(max(1,w/14))-.5)*w
                l=3.23
                A=(*self.p(u,z*1.06),h+rise+.237)
                B=(*self.p(u,0),h+rise+.237)
                for r in (-1,1):
                    D=(*self.p(u+l*r,z*1.06),h+.045)
                    face([A,B,(*self.p(u+l*r,z*.7),h+.045),D],c)
                    twig(A,D,.122,white,5)
                face([A,(*self.p(u+l,z*1.06),h+.043),(*self.p(u-l,z*1.06),h+.043)],ivory)
                self.part(u,z*1.069,2.23,.088,h+.204,1.07,'385663')
                for r in (-1,0,1):self.part(u+r*.52,z*1.075,.065,.14,h+.21,1.086,'d1d6d0')
        self.part(0,0,w+1.22,.253,h+rise+.044,.173,crest)

    def hall(self):
        w,d,y=self.w,self.d,self.step
        x=self.door;z=d*.5
        width=min(w-.62,22.58 if self.use!='gym' else w-.62)
        # A real door opening, with a separate upper collision volume that stops only the camera.
        if self.h>y:self.solid(0,0,w,d,y,self.h-y,self.wall)
        if self.use!='gym':self.part(0,0,w,d,y-.2,.20,'e4e1d7')
        for k in (-1,1):
            span=w*.5-k*x-2.015
            self.solid(x+k*(span*.5+2.015),z-.147,span,.31,-.041,y+.041,self.wall)
            q=w*.5-k*x-width*.5
            self.solid(x+k*(width+q)/2,0,q,d-.53,0,y-.01,self.wall)
        self.solid(0,-z+.117,w,.26,-.045,y+.045,self.wall)
        self.part(x,z-.14,4.04,.29,2.975,y-2.975,'e2e6de')
        self.part(x,0,width,d-.46,-.048,.043,'c5c5bd')
        if self.use!='gym':
            for i in (-1,1):
                px=x+i*(width*.5-.128)
                self.part(px,0,.18,d-.53,1.,.17,'9c8776')
                for v in (-.23,.23):
                    zz=v*d
                    self.part(px,zz,.23,2.37,1.336,1.43,'775443')
                    self.part(px,zz,.256,2.22,1.427,1.29,'decda7')
                    for j in range(4):self.part(px,zz+j*.46-.68,.27,.371,1.58,.769,'f9f4df')
                # Flank the teaching board with grilles, a door and a clock.
                xx=x+i*min(width*.391,5.14)
                self.part(xx,-z+.343,1.26,.104,.05,2.47,'805f48')
                self.part(xx,-z+.417,1.096,.056,.075,2.34,'b8845c')
                self.part(xx,-z+.461,.62,.059,1.61,.565,'586f73')
                self.part(xx+.39,-z+.519,.087,.126,.86,.19,'bca577')
                for j in range(4):self.part(xx,-z+.47,.833,.03,.21+j*.079,.026,'79593e')
            for u in np.arange(-width*.5+1.57,width*.5-.23,1.6):
                self.part(x+u,0,.024,d-.55,y-.208,.014,'a6a8a1')
            for v in np.arange(-z+1.77,z-.37,1.61):
                self.part(x,v,width,.022,y-.209,.018,'a6a8a1')
            if self.use=='class':
                self.part(x,-z+.44,6.31,.21,.862,.069,'765e48')
                self.part(x,-z+1.8,6.59,2.1,-.016,.081,'bf9167')
                self.solid(x+1.88,-z+1.985,1.16,.631,.02,.87,'986845')
                self.part(x+1.88,-z+1.985,1.31,.72,.89,.095,'765749')
                self.part(x,0.,1.05,.83,y-.54,.25,'778284')
                self.part(x,0.,.084,.113,y-.342,.293,'7d827e')
                self.part(x,-.43,.35,.072,y-.525,.19,'263b4d')
        for s in (-1,1):
            self.part(x+s*(width*.5-.043),0,.12,d-.47,0,.13,'717a76')
        for u in ([] if self.use=='gym' else np.arange(-width*.5+1.1,width*.5-.47,3.34)):
            for v in np.arange(-z+1.63,z-.28,3.01):
                self.part(x+u,v,1.421,.337,y-.267,.069,'fffff7')
        data['halls'].append([self.tag,*self.p(x,0),degrees(self.a),*self.p(x,z+4.1),self.use])
        self.part(x,-z+.311,6.07,.155,.89,1.86,'294b4b')
        caption={'class':'知 行 合 一   ·   求 实 创 新','dorm':'公 寓 服 务 中 心','canteen':'堂 食 区','lab':'工 程 实 践 中 心','clinic':'挂 号    /    咨 询','admin':'综 合 服 务 台','office':'接 待 处','shop':'重 科 书 屋','hotel':'前 台    RECEPTION','gym':'重 庆 科 技 大 学'}
        self.sign(caption[self.use],x,-z+.42,1.899,.392)
        for j in (-1,1):
            r=x+j*width*.244
            if self.use in ('class','canteen'):
                desk=self.use=='class'
                for i in range(int((width*.5-1.6)/(1.95 if desk else 2.51))):
                    u=x+j*(2.33+i*(1.95 if desk else 2.51))
                    for v in np.arange(-z+3.93,z-1.26,1.64 if desk else 2.66):
                        inst('Kit_Desk' if desk else 'Kit_Cafe',self.p(u,v),0,self.a)
                        bound(self.p(u,v+.19),1.29 if desk else 1.69,.92 if desk else 1.78,self.a,.84)
            elif self.use in ('lab','dorm','shop'):
                for k in range(int(width*.25)-1):
                    xx=x+j*(2.73+k*1.69)
                    inst('Kit_Locker',self.p(xx,-z+.634),0,self.a)
                    bound(self.p(xx,-z+.634),1.65,.55,self.a,1.91)
                self.solid(r,1.21,2.86,1.08,0,.94,'b28c68')
                self.part(r,1.21,3.,1.14,.94,.09,'ece8dd')
                if self.use=='lab':
                    for k in (-1,1):
                        self.part(r+k*.75,1.25,1.28,.86,1.04,.38,'4c7f89')
                        self.part(r+k*.75,1.16,1.28,.51,1.42,.45,'bed0ce')
                        cyl(self.p(r+k*.75,1.16),.21,1.856,.15,'465655')
            elif self.use!='gym':
                self.solid(r,-z+2.17,3.61,1.09,0,1.,'a97a59')
                self.part(r,-z+2.17,3.83,1.21,1.,.09,ivory)
                self.part(r,-z+2.11,.153,.194,1.09,.31,charcoal)
                self.part(r,-z+2.11,.73,.095,1.29,.46,'435765')
                seating(self.p(r,1.94),self.a)
            if self.use!='gym':
                cyl(self.p(x+j*(width/2-.69),z-1.31),.272,0,.66,'b68a72',10,.414)
                leaf(self.p(x+j*(width/2-.69),z-1.31),.57,.61,1.01,'5d8a53')
