from campus import *
import campus as C
from details import sports,hoops,south,waterside
from districts import *
def stadium(uv,length,width,deg,grass):
    o=P(*uv);a=radians(deg)
    def ob(x,z):return V(o,x,z,a)
    r=width/2
    axis=LineString([ob(-length/2+r,0),ob(length/2-r,0)])
    outer=axis.buffer(r,quad_segs=16)
    keep.append(outer.buffer(2.))
    data['fields'].append(list(outer.exterior.coords)[:-1])
    group("B%02d_Stadium"%C.zone)
    geo(outer,-.018,'cc6747')
    for i in range(7):
        lane=axis.buffer(r-.15-i*.774,quad_segs=16)
        geo(lane.boundary.buffer(.042,quad_segs=2),-.001,'fff5d6')
    geo(axis.buffer(r-5.,quad_segs=16),-.010,'65a45b' if grass else 'c65c3b')
    l=length*.67;w=width*.54
    for i in range(10):
        slab(rect(ob(l*((i+.5)/10-.5),0),l*.1001,w,a),-.007,('65ad5c' if i%2 else '7ab760') if grass else 'c96b4a')
    for x in (-l/2,0,l/2):slab(rect(ob(x,0),.115,w,a),-.001,'fff3d5')
    for z in (-w/2,w/2):slab(rect(ob(0,z),l,.115,a),-.001,'fff3d5')
    geo(Point(o).buffer(w*.19).boundary.buffer(.064),-.001,'fff3d5')
    for s in [-1,1]:
        for z in [-w*.16,w*.16]:
            cyl(ob(s*l*.5,z),.089,0,2.10,'fff5e9')
            bound(ob(s*l*.5,z),.16,.16,a,2.1)
        bar(ob(s*l*.5,-w*.16),ob(s*l*.5,w*.16),.115,2.05,.10,'fff5e9')
        for z in (-w*.27,w*.27):slab(rect(ob(s*l*.426,z),l*.15,.1,a),-.001,'fff3d5')
        slab(rect(ob(s*l*.352,0),.1,w*.54,a),-.001,'fff3d5')
    for j in range(4):
        box(ob(0,-r-1.-j*.95),length*.45,.98,-.04,.4+j*.4,'c8c8bd',a,'e4e2d7')
        bound(ob(0,-r-1.-j*.95),length*.45,.98,a,.4+j*.4)
    for x in (-.29,.29):
        for z in (-1,1):
            ot=ob(x*length,z*(r+1))
            cyl(ot,.18,0,11.,'738592',8,.105)
            box(ot,2.5,.25,.0+11,.99,'5e7180',a)
            box(V(ot,0,-.15*z,a),2.36,.09,11.05,.87,'fff5cf',a)
            bound(ot,.3,.3,a,11)
    sports(o,length,width,a,C.zone)
def court(uv,w,d,a=0):
    o=P(*uv);a=radians(a)
    g=Polygon(rect(o,w,d,a))
    keep.append(g.buffer(.5));save_geo("fields",g)
    group("B%02d_Courts"%C.zone)
    slab(rect(o,w,d,a),-.016,'529d9e')
    slab(rect(o,w*.83,d*.84,a),-.012,'4d8898')
    geo(Polygon(rect(o,w*.83,d*.84,a)).exterior.buffer(.054),-.005,'fff9dc')
    slab(rect(o,.1,d*.84,a),-.001,'fffada')
    geo(Point(o).buffer(1.8).exterior.buffer(.048),-.005,'fffada')
    for s in (-1,1):
        p=V(o,s*w*.444,0,a)
        cyl(p,.1,0,3.28,'395b61')
        box(p,.15,1.54,2.70,.96,'f5eac9',a)

        bound(p,.17,.17,a,3.4)
    hoops(o,w,d,a)

academics()
district(3,"立人运动场",(238,1473),(238,1474),-90)
stadium((238,1473),151,93,-54,True)
for x in [365,396]:
    for y in (1354,1420,1541,1598):court((x,y),26.,13.46,-54)
for x in (179,241,303):court((x,1288),27.,14.,36)
west()
east()
accommodation()
district(18,"网球馆",(963,673),(984,715),-35)
b=factory('Tennis',(958,674),61.,29.,'网球馆','b6c0bd',-35,12.07)
tennis(b)
for j in range(12):b.part((j-5.5)*4.82,-14.54,3.96,.19,3.21,6.67,'c27b56')
district(19,"体育馆",(1061,920),(972,917),90)
gym()
district(20,"立德运动场",(903,949),(903,948),-90)
stadium((903,950),132.,64.,-54,True)
for x in (875,910,945):court((x,791),24.2,14.,-54)
district(23,"北区球场",(382,1082),(382,1080),-35)
for j in range(14):court((209+j*25,1209-j*17.58),23.5,13.5,-89.)
services()
data['places'].sort(key=lambda r:r[0])
# Gate, lanterns, signs and furniture.
def gate(uv,deg,label,main):
    group('Gates')
    o=P(*uv);a=radians(deg)
    def loc(x,z):return V(o,x,z,a)
    w=40 if main else 24
    plaza(o,w+3,20,a)
    for s in (-1,1):
        for x in (6.9,w*.465):
            p=loc(s*x,0)
            box(p,1.5,3.05,.0,5.08,'ebe0c9',a)
            box(p,1.08,3.12,.0,4.5,'ba7653',a)
            bound(p,1.5,3.12,a,5.08)
        p=loc(s*(w*.25+2.8),0)
        span=w/2-7
        box(p,span,2.57,0,.98,'6e594d',a)
        box(p,span,2.54,.98,2.4,'497487',a)
        box(p,span+1,3.24,3.37,.27,'ede9d6',a)
        bound(p,span,2.57,a,4.6)
        for j in range(1,9):
            box(V(p,(j/9-.5)*span,0,a),.10,2.71,1.,2.37,'b6c8c7',a)
        for j in range(3):box(loc(s*(2.95+j*1.15),1.5),.13,.18,.01,1.,'a29583',a)
    box(o,w+1.2,4.75,4.86,.42,'e7dfca',a,'f9f1df',True)
    box(loc(0,.07),w-2.,3.06,5.27,1.17,'fbf8e9',a)
    for j in range(3):box(loc(0,0),w+1.5+j*.30,4.40+j*.27,6.43+j*.23,.135,'e2c9a2',a,'fdf4d6',True)
    box(loc(0,0),15.6,4.86,4.63,1.92,'f6f0df',a,'faf4e4',True)
    for s in (1,-1):
        sign('重庆科技大学',loc(0,s*2.48),5.81,a if s==1 else a+pi,1.35,'913536')
        sign('CHONGQING UNIVERSITY OF SCIENCE AND TECHNOLOGY',loc(0,s*2.483),4.99,a if s==1 else a+pi,.243,'77594a')
        sign(label,loc(s*(w*.25+3.5),1.59),5.87,a,.61,'774535')
    if main:
        for s in [-1,1]:
            pl=loc(s*9.6,5.7)
            box(pl,6.,1.60,.0,.41,'d2b291',a,'72a454')
            bound(pl,6.,1.60,a,.4)
            for j in range(6):
                cyl(V(pl,j-.4*6,0,a),.66,.39,.56,'5d994e',8,.45)
                cyl(V(pl,j-.4*6,0,a),.45,.92,.24,'ed8b97',7,.31)
        for i in range(7):
            slab(rect(loc(0,3.5+i*.57),5.7,.22,a),-.001,'fbefcf')
south()
gate((92,1654),126,'西 门',False)
gate((1594,985),-38,'东 门',False)
entry("西门",(72,1654),126)
entry("东门",(1615,990),-38)
# The island pavilion is open on all sides.
group('Island')
o=P(1062,1302)
for j in range(6):
    p=V(o,2.75,0,j*pi/3)
    cyl(p,.15,.0,3.09,'944535')
    bound(p,.3,.3,0,3.1)
cyl(o,4.1,3.,.30,'9e4b39',6,3.9)
cyl(o,4.16,3.3,1.97,'364e59',6,.51)
cyl(o,.62,5.28,.82,'e5ae61',6,.12)

for u,v,heading in [(515,1632,180),(676,1499,0),(947,1350,-25),(1287,1021,0),(376,1643,0),(764,1709,0),(966,1500,0),(1060,1362,0),(1002,1300,90),(568,1300,-12),(1335,1005,0)]:
    seating(P(u,v),NORTH+radians(heading))
group('Avenue')
for u,v,aa in [(714,1790,36),(748,1783,36),(926,1365,0),(779,1153,0),(423,1542,36),(1248,1781,36),(1320,1206,36),(611,1497,36),(1468,988,36)]:
    for s in (-1,1):add_light(V(P(u,v),s*5.42,0,radians(aa)),radians(aa))
for uv in [(718,1830),(751,1660),(1062,1314),(244,1483),(917,952)]:bell(uv)
data['bells'][1]=V(P(732,1586),9.,39.7,NORTH)
# Dwarf azaleas and stone borders leading to the gate and along the library forecourt.
group("Beds")
def bed(o,a,ln):
    box(o,ln,.93,-.04,.26,'caac91',a,'7b7650')
    box(o,ln-.18,.79,.18,.26,'668c43',a,'84ab50')
    bound(o,ln,.94,a,.47)
    keep.append(Polygon(rect(o,ln+1,1.61,a)))
    for j in range(round(ln*2.15)):
        p=V(o,rng.uniform(-ln*.48,ln*.48),rng.uniform(-.26,.26),a)
        sz=rng.uniform(.11,.24)
        cyl(p,sz,.41,sz*.88,rng.choice(['90b854','698f44','538849','8cb957']),6,sz*.69)
        cyl(p,sz*.66,.41+sz*.88,sz*.53,rng.choice(['eb7688','f0a58b','fada88','f2839a','d95165']),5,sz*.49)
for s in (-1,1):
    for d in (10.,16.,-8.4):
        bed(V(P(732,1936),s*11.95,d,NORTH),radians(126),5.8)


    for v in (1756,1769,1800,1833,1845,1866):
        bed(V(P(732,v),s*8.9,0,NORTH),NORTH+pi/2,5.74)
waterside()
from streets import roadsides
roadsides()
for u in range(65,1467,12):
    if 661<u<804:continue
    data['trees'].append([*P(u,1993),int(u/12)%3,1.53,1.])
# Combine road polygons before tessellation to keep intersections flush. No stacked road planes.
group('Paving')
roads=unary_union(paths[0])
pavement=unary_union(plazas).union(roads.buffer(1.24))
walks=unary_union(paths[1])
sidewalk=pavement.difference(roads).difference(water)
geo(sidewalk.difference(C.pit),-.022,'e9dcca')
geo(roads.difference(water).difference(C.pit),-.026,'919591')
geo(roads.boundary.buffer(.094).difference(water).difference(C.pit),-.014,'f5d990')
geo(walks.difference(pavement).difference(water).difference(C.pit),-.018,'d8b991')
geo(bridges,-.009,'ce9869')
geo(unary_union(paths[2]),-.037,'6a747e')
# Verify that waypoints can be reached from the gate before scattering trees.
protected=unary_union([*keep,roads.buffer(2.),walks.buffer(1.5)])
blocks=unary_union(built)
if __name__=='__main__':
    from landscape import finish
    finish(protected,blocks)
