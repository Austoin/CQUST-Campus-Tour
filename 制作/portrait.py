"""Adapt the four supplied views to the existing Sakura armature. All sizes in meters."""
import bpy, bmesh, math
from mathutils import Vector
from math import pi,sin,cos,exp,sqrt
from pathlib import Path
root=Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0,str(root/'制作'))
R=bpy.data.objects['Sakura_Rig']
M=bpy.data.objects['Sakura_Mesh']
E=bpy.data.objects['Sakura_Expressions']
S=bpy.context.scene
def sat(t):return max(0.,min(1.,t))
def ease(t):t=sat(t);return t*t*(3-2*t)
def tint(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1.,)
def mix(a,b,k):return tuple(x+(y-x)*k for x,y in zip(a,b))
def restyle():
    assert len(M.data.vertices)==33918
    # Surface slots keep skin, cloth and hair lighting independent after GLB import.
    for name in ['Porcelain','PetalHair','Broadcloth','Knit']:
        m=M.data.materials[0].copy();m.name='Sakura_'+name
        M.data.materials.append(m)
    import numpy as np
    mat=np.empty(len(M.data.polygons),dtype=np.int32)
    M.data.polygons.foreach_get('material_index',mat)
    for p in M.data.polygons:
        i=p.vertices[0]
        if i<3699 or 4388<=i<4666 or 12740<=i<12983:mat[p.index]=2
        elif i>=21593:mat[p.index]=3
        elif 8854<=i<12740 or 16802<=i<19543:mat[p.index]=4
        elif 5650<=i<7716 and p.center.z<.399:mat[p.index]=5
    M.data.polygons.foreach_set('material_index',mat)
    ca=M.data.color_attributes['Tint']
    for v in M.data.vertices:
        i=v.index
        x,y,z=v.co
        c=ca.data[i].color[:]
        if 5650<=i<7716 and z<.378:
            v.co.x=(x-(.101 if x>0 else -.101))*.94+(.101 if x>0 else -.101)
            v.co.y*=.926
            c=mix(tint('282325'),tint('484145'),.16+.32*abs(v.normal.x)+.16*sat((z-.17)*5))
        if 20593<=i<21593:
            # Replace the long black insert with a plain, opaque white lining.
            # Reprofile the existing fitted leg openings and soften their thigh weights.
            low=.728+.069*ease((abs(x)-.016)/.122)
            v.co.z=low+sat((z-.672)/.250)*(.855-low)
            v.co.x*=.921
            v.co.y*=.899
            c=tint('FFFDF8')
            for j in list(v.groups):
                g=M.vertex_groups[j.group]
                if g.name.startswith('Thigh'):
                    amount=j.weight*.22
                    g.add([i],amount,'SUBTRACT')
                    M.vertex_groups['Pelvis'].add([i],amount,'ADD')
        if 16802<=i<20593:
            v.co.z-=.026*ease((.859-z)/.18)
            v.co.x*=1+.014*ease((.857-z)/.21)
            v.co.y*=1.+.045*ease((.865-z)/.061)
            if 16802<=i<19543:
                c=mix(c,tint('5B302F'),.51)
            elif 19543<=i<19825:c=tint('FFF6ED')
            else:c=mix(c,tint('482221'),.53)
        if 8854<=i<12740:
            if c[0]>c[1]*1.9 and c[0]>.17:c=mix(c,tint('C43B42'),.42)
            if 8854<=i<11440:
                # Sharpen the split jacket at the two front darts.
                v.co.z-=ease((.916-z)/.067)*ease(-y/.064)*(.009+.022*exp(-((abs(x)-.068)/.037)**2))
                c=mix(c,tint('7B2830'),.12*abs(v.normal.x)**3+.16*exp(-((z-.948)/.053)**2))
        if 16077<=i<16802:
            v.co.x*=1.116
            v.co.z=1.177+(z-1.177)*1.22
            v.co.y-=.006
            c=mix(c,tint('FFE762'),.68 if c[0]>.60 else .38)
        if 21593<=i<27540:
            # Broad ash-beige fringe. Keep individual ridges around the parting.
            h=.81*sat((z-1.36)/.226)+.18*sat(-v.normal.y)
            shine=exp(-((z-1.553-.004*sin(180*x)-.009*cos(62*x))/.013)**2)
            c=mix(mix(tint('B39991'),tint('E7DAD0'),h),tint('FFF6E7'),.43*shine)
            if 23427<=i<23863:
                v.co.z-=.006*ease((1.511-z)/.083)
                v.co.x*=1.045
            if 23863<=i<27540:
                v.co.z+=.010*ease((1.507-z)/.057)
            if 22317<=i<23427:
                v.co.z-=.008*ease((z-1.459)/.096)
        ca.data[i].color=c
    bpy.data.objects.remove(E,do_unlink=True)
    bm=bmesh.new()
    bm.from_mesh(M.data)
    # Keep the existing ears, neck and skull cap. Rebuild the face, eyes and fringe together.
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index>=22317 or 131<=v.index<5650],context='VERTS')
    bm.to_mesh(M.data);bm.free()
    M.data.update()
class Part:
    def __init__(self):
        self.v=[];self.f=[];self.c=[];self.weights=[]
    def vertex(self,p,c,ws):
        self.v.append(tuple(p));self.c.append(c if type(c)!=str else tint(c));self.weights.append(ws)
        return len(self.v)-1
    def loft(self,rings,cap=True):
        for a,b in zip(rings,rings[1:]):
            for i in range(len(a)):
                self.f.append((a[i-1],a[i],b[i],b[i-1]))
        if cap:self.f.extend([tuple(reversed(rings[0])),tuple(rings[-1])])
    def object(self,name,slot=0,smooth=True):
        d=bpy.data.meshes.new(name);d.from_pydata(self.v,[],self.f);d.update()
        ca=d.color_attributes.new(name="Tint",type='FLOAT_COLOR',domain='POINT')
        for i,c in enumerate(self.c):ca.data[i].color=c
        d.materials.append(M.data.materials[slot])
        obj=bpy.data.objects.new(name,d)
        S.collection.objects.link(obj)
        obj.parent=R
        for i,weights in enumerate(self.weights):
            for b,w in weights.items():
                if w>.000001:
                    vg=obj.vertex_groups.get(b) or obj.vertex_groups.new(name=b)
                    vg.add([i],w,'REPLACE')
        mesh=bmesh.new();mesh.from_mesh(d)
        bmesh.ops.recalc_face_normals(mesh,faces=list(mesh.faces))
        bmesh.ops.triangulate(mesh,faces=[f for f in mesh.faces if len(f.verts)>4])
        mesh.to_mesh(d);mesh.free()
        for f in d.polygons:f.use_smooth=smooth and len(f.vertices)>3
        d.update()
        obj.modifiers.new('Sakura','ARMATURE').object=R
        obj.select_set(True)
        print('built',name,len(d.vertices),len(d.polygons))
        return obj
def groom():
    part=Part()
    def strand(points,layer=0,side='',radius=.38,sections=12):
        # Catmull-Rom guides, tapered elliptic sections. Width and thickness in mm.
        rings=[]
        tier=len(part.v)//12
        for j in range((len(points)-1)*4+1):
            i=min(j//4,len(points)-2);t=j*.25-i
            a,b,c,d=[Vector(points[k]) for k in (max(i-1,0),i,i+1,min(i+2,len(points)-1))]
            x,y,z,w=.001*(b+.5*((c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
            w=max(.00062,w)
            # Stagger hidden roots inside the mass to keep cap planes distinct.
            z+=.00171*math.sin(tier*1.23)*(1-ease(j/6))
            y+=.00133*math.cos(tier*1.73)*(1-ease(j/7))
            if layer==4 and y<-.084 and z>1.436:y+=.007*ease((1.535-z)/.072)
            if layer==6:
                x*=.913
                if z>1.565:x*=1.-.134*ease((z-1.565)/.039)
            if layer<4:
                x*=1.-.082*ease((1.478-z)/.245)
                y+=.047*ease((1.441-z)/.25)
                if layer!=3:
                    y-=.029*ease((1.125-z)/.126)
                    if layer==0:y-=.041*ease((1.44-z)/.11)
                    if layer==1:y-=.019*ease((1.42-z)/.19)
                    z+=.045*ease((1.14-z)/.147)
            ang=.93*max(-1.,min(1.,x/.185))
            u=Vector((cos(ang),-sin(ang),0));v=Vector((sin(ang),cos(ang),0))
            if layer==5:
                u=Vector((.08,1.,0)).normalized()
                v=Vector((1.,-.08,0.)).normalized()
            elif layer==6:
                u=Vector((0.,0.,1.))
                v=Vector((1.,0.,0.))
            ring=[]
            if layer>=4:
                q=(.72 if layer==5 else .54)*ease((1.352-z)/.16)
                weights={'Cranium':1-q,'Torso02':q}
            else:
                q=ease((1.554-z)/.147)
                s=ease((1.36-z)/.185)
                if side:
                    weights={'Cranium':1-q,'Tail'+side:q*(1-s),'Curl'+side:q*s}
                else:weights={'Cranium':1-q,'Hair.Root':q*(1-s),'Hair.End':q*s}
            for k in range(sections):
                a=k*2*pi/sections
                pos=Vector((x,y,z))+w*(cos(a)*u+sin(a)*radius*v)
                light=.36+.33*sat((z-1.034)/.51)+.18*sin(a)-.082*abs(cos(a))
                light+=.057*cos(x*73+z*6)+.044*cos(3*a)
                if layer==0:light-=.22
                if layer in (2,3):light+=.095
                if layer==6:light=.51+.058*cos(a)
                if layer==5:light+=.081
                gleam=.38*exp(-((z-1.283+.023*cos(x*22))/.037)**2)+.32*exp(-((z-1.542+.015*sin(x*53))/.024)**2)
                color=mix(tint('B19C94'),tint('E5DAD0'),sat(light-.066*abs(sin(5*a))+.03*cos(9*a)))
                color=mix(color,tint('FFF8EF'),gleam*sat(sin(a)+.28))
                ring.append(part.vertex(pos,color,weights))
            rings.append(ring)
        part.loft(rings)
    # Smooth underlayer joins the nape to the shoulders. The middle layer overlaps it.
    for i in range(-3,4):
        k=i/3;u=abs(k)
        strand([(68*k,62,1556-17*u,19),(102*k,125-57*u*u,1445,42),(123*k,126-55*u*u,1313,48),
                (155*k,148-77*u*u,1162,42),(133*k,123-56*u*u,1060+43*u,19),(119*k,109-57*u*u,1032+50*u,2)],0,radius=.69)
    for i in range(-4,5):
        k=i/4;u=abs(k)
        z=984+82*u+13*cos(i*2.14)
        strand([(62*k,30,1602-17*u,14),(93*k,121-37*u*u,1544,30),(117*k,155-68*u*u,1448,36),
                (141*k,163-88*u*u,1305,39),(177*k,187-98*u*u,1161,38),(165*k,178-78*u*u,1100+23*u,30),
                (143*k,141-61*u*u,z+21,11),(128*k,115-50*u*u,z,1.3)],1,radius=.645)
    for i in range(-3,5):
        k=(i-.5)/4;u=abs(k)
        z=976+67*u+11*cos(4.3*i)
        strand([(73*k,51,1604-18*u,10),(96*k,128-36*u*u,1551,25),
                (107*k,170-53*u*u,1463,30),(142*k,180-72*u*u,1274,32),(178*k,206-96*u*u,1147,31),
                (158*k,185-72*u*u,z+51,22),(151*k,161-75*u*u,z+13,9),(125*k,131-65*u*u,z,1)],2,radius=.45)
    # The two short tied sections are distinct from the longer loose hair.
    for s,side in ((1,'.L'),(-1,'.R')):
        for i in range(3):
            strand([((108+i*2)*s,81+6*i,1547+4*i,12+i),(123*s,95+7*i,1525,19),(135*s,82+19*i,1445,20),
                    ((155+7*i)*s,74+24*i,1378,26),((175+8*i)*s,111+15*i,1350-10*i,22),
                    ((197+4*i)*s,142+13*i,1335-12*i,11),((212+4*i)*s,178+9*i,1332-11*i,.85)],3,side,.61)
        strand([(117*s,83,1541,5),(126*s,80,1470,8),(159*s,62,1393,7),(196*s,108,1349,4),(212*s,137,1345,1)],3,side,.39,8)
        # Swept temple lock wraps the leading edge of the helix. Its narrow
        # axis faces the camera from the front; its broad axis reads in profile.
        strand([(78*s,-19,1595,9),(106*s,-25,1543,19),(109*s,-13,1485,17),
                (102*s,-5,1433,14),(88*s,-12,1394,15),(78*s,-48,1353,12),
                (68*s,-100,1311,11),(62*s,-152,1276,10),(59*s,-165,1246,9),
                (58*s,-159,1196,4),(58*s,-165,1179,.75)],5,radius=.63,sections=14)
        strand([(72*s,-11,1587,5),(108*s,-25,1503,7),(103*s,-13,1441,6),
                (93*s,-22,1397,5),(78*s,-56,1350,4),(69*s,-106,1312,1)],5,radius=.62)
        strand([(79*s,-50,1512,10),(94*s,-52,1471,16),(94*s,-58,1437,12),
                (83*s,-74,1414,6),(61*s,-84,1399,.6)],4,radius=.54)
    # Tapered fringe from the crown to the short centre tip between the eyes.
    strand([(-13,-15,1611,13),(-17,-76,1591,24),(-10,-114,1552,22),(0,-130,1502,21),
            (11,-132,1461,14),(12,-130,1439,6),(5,-124,1424,.7)],4,radius=.50,sections=16)
    strand([(2,-21,1612,11),(11,-82,1585,19),(23,-111,1540,17),(25,-123,1490,13),
            (16,-128,1449,6),(8,-127,1431,.7)],4,radius=.57)
    for s in [-1,1]:
        strand([(23*s,-22,1609,13),(48*s,-75,1580,23),(58*s,-101,1536,23),
                (72*s,-108,1491,15),(83*s,-97,1455,7),(85*s,-87,1439,.7)],4,radius=.64)
        # Swept bands are directed back towards the tie instead of ending over the ear.
        for j in range(5):
            strand([((49+8*j)*s,-42,1571-23*j,12),((84+6*j)*s,-23,1574-22*j,19),
                    ((102+4*j)*s,5,1577-20*j,21),((104+4*j)*s,45,1566-14*j,17),
                    ((105+4*j)*s,86,1558-5*j,11),((109+3*j)*s,101+1.23*j,1558-4*j,4.6)],6,radius=.50)
        for j in range(3):
            strand([((38+10*j)*s,-28,1603-4*j,10),((61+9*j)*s,-65+16*j,1571,20),
                    ((76+9*j)*s,-84+17*j,1522,22),((79+9*j)*s,-82+16*j,1486,16),
                    ((72+10*j)*s,-76+15*j,1453+5*j,6),((66+9*j)*s,-72+13*j,1430+11*j,.7)],5,radius=.47)
        strand([(37*s,-11,1608,9),(61*s,-23,1586,13),(84*s,-42,1549,17),
                (98*s,-37,1519,14),(102*s,-28,1488,13),(96*s,-34,1456,10),(89*s,-46,1439,1)],5,radius=.74)
        strand([(33*s,-8,1606,13),(71*s,-35,1581,20),(92*s,-53,1532,22),
                (97*s,-44,1478,21),(92*s,-54,1436,13),(80*s,-64,1413,1)],5,radius=.67)
        strand([(11*s,-15,1613,10),(21*s,-74,1594,18),(36*s,-116,1547,17),
                (42*s,-124,1513,13),(48*s,-123,1486,8),(57*s,-120,1470,1.0)],4,radius=.53)
        strand([(13*s,-57,1599,7),(48*s,-105,1559,11),(54*s,-118,1521,9),(72*s,-114,1470,3),
                (75*s,-93,1449,.4)],4,radius=.55,sections=10)
    strand([(-22,-88,1588,10),(-32,-119,1544,10),(-30,-136,1506,6),(-23,-134,1475,4),(-9,-132,1453,.5)],4,radius=.61)
    part.object("Sakura_Silk",3)
    ribbon=Part()
    for s in [-1,1]:
        rings=[]
        for j in range(24):
            row=[]
            a=j*pi/12
            for k in range(10):
                b=k*pi/5;d=.027+.005*cos(b)
                row.append(ribbon.vertex((s*(.110+.42*d*cos(a)+.0057*sin(b)),.090+.829*d*cos(a),1.551+.88*d*sin(a)),
                    '302A30' if sin(b)<.65 else '484048',{'Cranium':1.}))
            rings.append(row)
        ribbon.loft(rings+[rings[0]],False)
    ribbon.object('Sakura_Ties')
def ears():
    # The slightly forward-tilted rim surrounds a shaded, recessed concha.
    ear=Part()
    for s in (-1,1):
        rings=[]
        for r,x,color in [(.36,.076,'E0A692'),(.86,.088,'E4B59D'),(1.,.097,'EBC6AE'),
                            (.98,.102,'FFE3CC'),(.87,.106,'FFEBD4'),(.73,.104,'F1CAB0'),
                            (.62,.101,'E9C3AE'),(.49,.099,'ECC7AE'),(.38,.100,'E6B89C'),
                            (.28,.102,'F5CDB3'),(.09,.100,'DCAC95')]:
            row=[]
            for j in range(32):
                t=pi*j/16
                y=.017+r*(.0216*cos(t)*(.94+.16*sin(t))+.007*sin(t))
                z=1.444+r*.033*sin(t)
                amp=.004*sin(t)+.002*cos(t)
                row.append(ear.vertex((s*(x+amp),y,z),color,{'Cranium':1.}))
            rings.append(row)
        ear.loft(rings)
    ear.object('Sakura_Ears',2)

def footwear():
    prev=bpy.data.objects.get('Sakura_Sneakers')
    if prev:bpy.data.objects.remove(prev,do_unlink=True)
    part=Part()
    for s,side in [(1,'.L'),(-1,'.R')]:
        def foot(x,y,z,c,shin=None):
            # Retain the toe hinge so the sole can roll through stance.
            t=ease((-y-55)/47.)
            b=ease((z-85)/65) if shin is None else shin
            weights={'Shin'+side:b,'Ankle'+side:(1-t)*(1-b),'Toes'+side:t*(1-b)}
            return part.vertex(((s*110+x)*.001,y*.001,z*.001),c,weights)
        outline=[(-154,9,36),(-151,24,49),(-141,39,59),(-126,46,66),(-95,48,71),
                 (-76,47,77),(-58,45,93),(-39,43,116),(-23,42,130),(5,41,130),(34,40,124),(49,37,114),(60,29,96),(65,10,70)]
        rings=[]
        xy=[(w,u) for u,w,h in outline]+[(-w,u) for u,w,h in reversed(outline)]
        for z,wid,c in [(0,-.8,'36242A'),(1.3,1.5,'39262D'),(10,1.5,'483138'),(12,1.5,'61413D'),(14,1.,'BF8568'),(16,1.,'7A524A'),(19,0,'6E473E')]:
            row=[]
            for x,y in xy:
                rise=6*ease((-y-121)/33)+3*ease((y-43)/22)+5*ease((y+65)/25)*ease((-y-1)/31)
                row.append(foot(x+(wid if x>0 else -wid),y,z+rise,c))
            rings.append(row)
        part.loft(rings)
        rings=[]
        for y,w,h in outline:
            row=[]
            for j in range(24):
                a=-j*pi/12
                x=w*abs(cos(a))**.76*(1 if cos(a)>0 else -1)
                z=15+(h-15)*(.5+.5*abs(sin(a))**.79*(1 if sin(a)>0 else -1))
                color=mix(tint('75473E'),tint('A57260'),sat(.34+sin(a)*.54))
                if y>35:color=mix(color,tint('623F39'),.49)
                row.append(foot(x,y+(.99 if y==-154 else (-.98 if y==65 else 0)),z,color))
            rings.append(row)
        part.loft(rings)
        def loop(values):
            rings=[]
            for z,center,w,d,col in values:
                row=[]
                for j in range(32):
                    th=j*pi/16
                    yy=center+d*sin(th)
                    row.append(foot(w*cos(th)-s*(z-99)*.048,yy,z,col))
                rings.append(row)
            part.loft(rings)
        loop([(64,4,38,50,'774C42'),(82,5,42,54,'8B5C4E'),(99,5,44,54,'88544A'),(119,11,43,52,'855349'),(142,14,41,50,'916054'),(167,15,42,51,'966255'),(185,15,43,52,'9B6B5E'),(194,15,44,53,'A37163'),(196,15,44,53,'6B433F')])
        for z in [116,149]:
            loop([(z-7,12,42,51,'532D2A'),(z-5,12,45.6,54,'492D2D'),(z+4,12,45.6,54,'563231'),(z+6,12,43,52,'442727')])
            # Brass clasp on the outer side of each tobacco-brown strap.
            for y0,y1,z0,z1 in [(-22,-19,z-8,z+8),(-5,-2,z-8,z+8),(-19,-5,z+5,z+8),(-19,-5,z-8,z-5)]:
                rings=[]
                for xx in ((37.,40.) if (y1-y0)<5 else (37.3,40.3)):
                    rings.append([foot(s*xx,yy,zz,'D8AB71') for yy,zz in [(y0,z0),(y0,z1),(y1,z1),(y1,z0)]])
                part.loft(rings)
        # Continuous opaque knit from the boot top to below the knee.
        rings=[]
        for z,x,y,w,d,col in [(146,108,15,31,35,'2D2528'),(205,106,14,32,36,'352F31'),(248,104,16,36,41,'393437'),(301,101,17,45,47,'3D3839'),(342,101,14,49,54,'413B3C'),(374,99,10,50,54,'3E393B'),(400,95,4,46,52,'383135'),(406,94,3,47,53,'292427'),(414,93,1,46,52,'302A2E'),(417,93,1,46,51,'413A3B'),(417.5,93,1,35,42,'332D30')]:
            row=[]
            for j in range(32):
                a=j*pi/16
                row.append(part.vertex(((x*s+w*cos(a))*.001,(y+d*sin(a))*.001,z*.001),col,{'Shin'+side:1}))
            rings.append(row)
        part.loft(rings,False)
    part.object("Sakura_Boots")
restyle()
from face import make_portrait
make_portrait(Part,R,M,tint,mix,sat,ease)
groom()
ears()
footwear()
for ob in S.objects:ob.select_set(True)
bpy.context.view_layer.objects.active=R
