"""Campus geometry in metres. Pixel frame 1780 x 2118 of the General Affairs campus plan."""
from math import pi,cos,sin,atan2,hypot,radians,ceil,sqrt
from pathlib import Path
from collections import defaultdict
import json,random
import numpy as np
import shapely as sh
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely.affinity import rotate
root=Path(__file__).resolve().parents[1]
rng=random.Random(1951)
data={k:[] for k in ('paths','parks','blocks','lakes','fields','colliders','signs','trees','places','bells','gates','lights')}
batches=defaultdict(lambda:[[],[],[]])
blocked=[]; keep=[];built=[];style='Field';name='Base'
NORTH=radians(36)
def P(u,v):
    return V((-73.6,-57.4),(u-732)*.52,(v-1586)*.52,NORTH)
def pts(path):return [P(*p) for p in path]
def V(o,x,z,a=0):return (o[0]+x*cos(a)-z*sin(a),o[1]+x*sin(a)+z*cos(a))
def mid(a,b):return ((a[0]+b[0])*.5,(a[1]+b[1])*.5)
def angle(a,b):return atan2(b[1]-a[1],b[0]-a[0])
def distance(a,b):return hypot(b[0]-a[0],b[1]-a[1])
def rect(o,w,d,a):
    return [V(o,x*w/2,z*d/2,a) for x,z in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def bound(o,w,d,a,h=8,y=0,kind=1):
    data['colliders'].append([*o,w,d,a,h,y,kind])
def barrier(a,b,w=.22,h=4.,kind=2):
    bound(mid(a,b),distance(a,b)+.13,w,angle(a,b),h,0,kind)
def group(s):
    global name
    name=s
def face(verts,c):
    vs,fs,cs=batches[name]
    n=len(vs)
    vs.extend([(x,-z,h) for x,z,h in verts])
    cs.extend([int(c,16)]*len(verts))
    for j in range(1,len(verts)-1):fs.append((n,n+j,n+j+1))
def slab(points,h,c):
    face([(*p,h) for p in reversed(points)],c)
def side(p,q,lo,hi,c):
    face([(*q,lo),(*p,lo),(*p,hi),(*q,hi)],c)
def box(o,w,d,bottom,h,c,a=0,top=None,base=False):
    corners=rect(o,w,d,a)
    for i,p in enumerate(corners):side(p,corners[(i+1)%4],bottom,bottom+h,c)
    slab(corners,bottom+h,top or c)
    if base:face([(*p,bottom) for p in corners],c)
def bar(p,q,width,y,h,c):
    box(mid(p,q),distance(p,q),width,y,h,c,angle(p,q))
def cyl(o,r,bottom,h,c,n=10,rt=None):
    r2=r if rt==None else rt
    lo=[V(o,r,0,2*pi*i/n) for i in range(n)]
    hi=[V(o,r2,0,2*pi*i/n) for i in range(n)]
    for i in range(n):face([(*lo[i],bottom),(*lo[i-1],bottom),(*hi[i-1],bottom+h),(*hi[i],bottom+h)],c)
    slab(hi,bottom+h,c)
def geo(g,h,c):
    if g.is_empty:return
    for t in sh.get_parts(sh.constrained_delaunay_triangles(g)):
        vs=list(t.exterior.coords)[:3]
        if not sh.is_ccw(t.exterior):vs.reverse()
        slab(vs,h,c)
def round_poly(path,amount):
    g=Polygon(pts(path))
    return g.buffer(-amount,quad_segs=4).buffer(amount,quad_segs=4).simplify(.24)
def save_geo(key,g):
    for p in sh.get_parts(g):
        if p.geom_type=='Polygon':data[key].append(list(p.exterior.coords)[:-1])
def sign(text,o,y,a,size,fg='fbf1cd',back=''):
    data['signs'].append([text,*o,y,a,size,fg,back])
def plaza(o,w,d,a=0,c='e4d7bf'):
    g=Polygon(rect(o,w,d,a))
    keep.append(g)
    plazas.append(g)
    data['parks'].append(list(g.exterior.coords)[:-1])
def line_path(coords,width=5.8,mode=0):
    path=pts(coords)
    line=LineString(path)
    data['paths'].append([path,width,mode])
    g=line.buffer(width/2,quad_segs=5)
    paths[mode].append(g)
    keep.append(g)
    return line
def marker(num,label,uv,land,heading=0):
    data['places'].append([num,label,*P(*uv),*P(*land),heading])
    keep.append(Point(P(*land)).buffer(3.2))
def entry(label,uv,head):
    data['gates'].append([label,*P(*uv),head])
    keep.append(Point(P(*uv)).buffer(5.))
def bell(uv):
    data['bells'].append(P(*uv))
    keep.append(Point(P(*uv)).buffer(3.5))
def add_light(o,a):
    data['lights'].append([*o,a])
    bound(o,.18,.18,a,3.45)
    keep.append(Point(o).buffer(.65))
    cyl(o,.16,0,.32,'485964',8,.12)
    cyl(o,.082,.30,3.45,'455761',8,.059)
    box(o,.40,.40,3.62,.48,'ffebbb',a)
    box(o,.52,.52,4.10,.11,'485560',a)
    box(o,.44,.44,3.58,.10,'49575d',a)
    for corner in rect(o,.39,.39,a):box(corner,.036,.036,3.65,.44,'4f5960',a)
    box(V(o,.395,0,a),.48,.055,2.02,1.32,'ad4254',a)
    box(V(o,.395,0,a),.48,.06,2.06,.055,'ffc878',a)
    box(V(o,.395,0,a),.65,.065,3.37,.06,'53616a',a)
    sign('重\n科',V(o,.395,.042,a),2.79,a,.275,'fff2dc')
def seating(o,a):
    for i in range(4):box(V(o,0,.135*i-.20,a),1.85,.114,.397,.06,'bb7148',a)
    for i in (0,1):box(V(o,0,-.245,a),1.85,.046,.55+i*.166,.135,'af6545',a)
    for x in [-.72,.72]:
        box(V(o,x,0,a),.078,.44,.02,.38,'404450',a)
        box(V(o,x,-.231,a),.071,.067,.269,.595,'404450',a)
    bound(o,1.8,.45,a,.76)
    keep.append(Point(o).buffer(1.3))
paths=[[],[],[],[]];plazas=[]
outline=pts([(53,1950),(62,1653),(94,1230),(1444,224),(1657,224),(1716,243),(1743,290),(1740,581),(1640,933),(1502,1443),(1471,1950),(1445,1983),(92,1983)])
campus=Polygon(outline)
data['outline']=outline
x1,z1,x2,z2=campus.bounds
data['extent']=[(x1+x2)*.5,(z1+z2)*.5,x2-x1,z2-z1]
data['landmarks']={k:P(*p) for k,p in {
    '灵秀湖':(971,1188),'湖心岛':(1062,1302),'通惠桥':(852,1254),'毓秀湖':(516,1563),
    '连秀湖':(1333,952),'桃花山':(158,1870),'红豆岭':(1130,1595),'李子坪':(1385,1555),
    '南门':(732,1946),'东门':(1597,990),'西门':(93,1654)}.items()}
group("Grass")
slab(rect((0,0),3300,3300,0),-.049,'8bb859')
group("Perimeter")
for i,p in enumerate(outline):
    q=outline[i-1]
    barrier(p,q,.65,5.)
    bar(p,q,.5,-.06,.65,'7e9485')
    bar(p,q,.60,.58,.095,'e2dcca')
    for t in np.arange(.003,.999,6./distance(p,q)):
        box(V(p,distance(p,q)*t,0,angle(p,q)),.57,.62,.0,1.13,'c9b79e',angle(p,q))

# First two pedestrian routes have real cuts in the shoreline and side rails.
line_path([(781,1151),(926,1365),(975,1450)],4.2,1)
line_path([(926,1365),(995,1347),(1034,1337),(1062,1302)],3.45,1)
line_path([(1054,1330),(1020,1294),(1048,1236),(1087,1225),(1111,1287),(1095,1359),(1052,1371),(1034,1337)],2.1,1)
# South axis and western loop
for path,width in [
    ([(63,1654),(425,1654),(602,1654),(656,1697),(702,1719),(732,1722),(776,1716),(826,1688),(857,1652),(1038,1652)],7.6),
    ([(732,1968),(732,1722)],12.8),
    ([(422,1805),(1245,1805),(1448,1805)],7.6),
    ([(419,1807),(417,1923),(446,1951),(1246,1951),(1285,1967),(1459,1967),(1463,1775),(1461,1622),(1251,1613)],6.3),
    ([(428,1925),(396,1975),(92,1975),(66,1956),(82,1654)],4.6),
    ([(1247,1951),(1247,1631),(1228,1530),(1167,1447),(1133,1461),(974,1457),(914,1495),(870,1551),(857,1652)],6.8),
    ([(990,1650),(990,1495),(974,1457)],4.7),
    ([(1238,1499),(1360,1426),(1454,1437),(1515,1460)],4.4),
    ([(1077,1804),(1077,1691),(1130,1670),(1247,1663)],4.7),
    ([(1306,1747),(1460,1747)],4.8),
    ([(424,1807),(424,1458),(439,1356),(469,1312),(594,1305),(651,1283),(781,1151)],6.0),
    ([(425,1497),(883,1497),(914,1495)],5.2),
    ([(605,1652),(605,1496)],4.7),
    ([(118,1654),(118,1313),(169,1260),(696,885),(714,806),(888,675),(1036,557),(1093,550),(1202,550)],5.25),
    ([(470,1312),(308,1306),(366,1273),(708,1047)],4.1),
    ([(242,1201),(265,1250)],4.4),
    ([(430,1068),(572,1275)],5.1),
    ([(620,940),(781,1151),(927,1114),(1000,1045),(1080,1015),(1127,1021),(1208,1075),(1272,1050),(1467,1001),(1622,1001)],6.5),
    ([(695,878),(719,897),(884,1114)],4.25),
    ([(1208,1075),(1218,1165),(1196,1221),(1168,1274),(1150,1373),(1167,1447)],6.35),
    ([(1466,858),(1467,1168),(1400,1168),(1320,1209),(1292,1224),(1309,1327),(1343,1450)],6.4),
    ([(1467,927),(1628,927)],5.6),
    ([(1306,1325),(1506,1351)],4.2),
    ([(888,743),(924,759),(978,759),(980,1060)],4.1),
    ([(118,1312),(329,1312),(425,1300),(470,1312)],4.3),
    # East residential drive follows the curved edge of the lake
    ([(1060,570),(1227,791),(1282,830),(1355,854),(1467,851),(1530,835),(1589,786),(1629,686),(1652,499),(1731,495)],5.65),
    ([(1196,550),(1231,501),(1268,504),(1337,534),(1401,533),(1452,515),(1652,499)],4.6),
    ([(1196,550),(1241,666),(1295,722),(1411,761),(1445,797),(1467,851)],4.8),
    ([(1411,761),(1451,715),(1454,624),(1410,573),(1401,533)],4.55),
    ([(1531,835),(1547,618),(1532,515)],4.),
    ([(1268,492),(1290,396),(1386,378),(1388,328),(1411,313),(1491,250),(1659,237),(1720,303),(1731,495)],5.),
    ([(1282,448),(1446,448),(1452,515)],3.85),
    ([(1446,448),(1464,313),(1597,313),(1683,412),(1720,412)],4.1),
    ([(1411,313),(1464,313),(1465,273)],3.5),
    ([(1455,368),(1559,384),(1595,456),(1652,499),(1685,413)],4.0),
]:line_path(path,width)
for line in [
    [(691,1810),(691,1951)],[(773,1810),(773,1951)],[(1131,1804),(1155,1885),(1193,1885)],
    [(425,1820),(234,1827),(231,1920)],[(381,1780),(425,1780)],[(300,1653),(300,1692)],
    [(687,1365),(687,1402),(880,1402),(928,1363)],[(875,1456),(879,1393)],[(567,1424),(424,1438)],
    [(817,1586),(871,1586)],[(676,1586),(605,1586)],[(735,1650),(732,1722)],
    [(1294,1222),(1232,1241),(1184,1238)],[(1299,1326),(1157,1354)],[(1352,1443),(1173,1382)],
    [(991,1480),(1158,1479),(1198,1491)],[(1250,1625),(1337,1510),(1426,1478)],
    [(1279,510),(1261,601),(1300,672),(1395,736),(1412,765)],[(1410,571),(1362,634),(1300,672)],
    [(118,1654),(118,1773),(147,1788),(187,1849),(147,1897),(100,1918)],
    [(771,1801),(841,1742),(984,1734)],[(980,1056),(985,839),(1141,838),(1155,1031)],
    [(1062,572),(984,643),(949,716)],[(979,759),(1079,762),(1103,782)],
    [(734,879),(873,780)],[(361,1266),(464,1305)],[(330,1345),(331,1602),(422,1603)],
]:line_path(line,2.85,1)
for line in [[(43,1194),(22,1987),(48,2015),(1488,2015),(1542,1914),(1552,1432),(1768,579),(1771,226),(1736,197),(-27,197)],
             [(432,1997),(432,2172)],[(883,175),(883,-87)]]:line_path(line,15.,2)
west=round_poly([(449,1510),(581,1510),(581,1622),(449,1622)],2.)
crescent=round_poly([(486,1696),(521,1717),(553,1721),(594,1702),(570,1756),(518,1761)],3.1)
lake=round_poly([(680,1285),(748,1200),(823,1151),(907,1140),(969,1118),(1019,1061),(1081,1052),(1148,1079),(1195,1112),(1196,1193),(1143,1289),(1131,1433),(1018,1438),(1023,1381),(971,1318),(943,1324),(922,1261),(879,1275),(820,1251),(764,1283),(739,1273),(688,1303)],6)
east=round_poly([(1173,1048),(1226,990),(1241,886),(1345,908),(1456,898),(1444,990),(1326,1015),(1198,1061)],5)
north=LineString(pts([(1015,589),(1146,795),(1242,907)])).buffer(3.25)
stream=LineString(pts([(1526,858),(1570,832),(1607,735),(1629,554),(1625,493),(1561,454),(1517,458)])).buffer(3.0)
island=round_poly([(981,1273),(1044,1194),(1100,1193),(1131,1224),(1127,1361),(1091,1408),(1031,1397)],9)
data['island']=list(island.exterior.coords)[:-1]
water=unary_union([west,crescent,lake,east,north,stream]).difference(island)
keep.append(water.buffer(1.2))
for g in (west,crescent,lake,east,north,stream):save_geo('lakes',g)
paths[1].append(lake.exterior.buffer(3.7).difference(lake.buffer(1.65)))
keep.append(paths[1][-1])
bridges=unary_union(paths[1][0:2]).intersection(water.buffer(1.7))
data["bridges"]=[]
save_geo("bridges",bridges)
group("Lake")
geo(water,-.019,'46aebd')
group("Shore")
geo(water.buffer(.56).difference(water),-.004,'e5c595')
geo(island.buffer(-.6),-.032,'72a756')
for ln in sh.get_parts(water.boundary.difference(bridges.buffer(.02))):
    arr=list(ln.coords)
    for p,q in zip(arr,arr[1:]):
        barrier(p,q,.17,3.8,2)
        bar(p,q,.24,-.036,.147,'cdbb9c')
group("Tonghui_bridge")
for ln in sh.get_parts(bridges.boundary.intersection(water.buffer(-.24))):
    arr=list(ln.coords)
    for p,q in zip(arr,arr[1:]):
        if distance(p,q)<.18:continue
        a=angle(p,q);n=max(1,ceil(distance(p,q)/2.7))
        barrier(p,q,.13,1.03,1)
        for i in range(n):
            center=V(p,(i+.4)*distance(p,q)/n,0,a)
            box(center,.165,.165,0,1.01,'933e2c',a)
            cyl(center,.126,1.,.105,'edb260',8)
        for y in (.34,.61,.88):bar(p,q,.09,y,.089,'ad503d')
for u,v in [(926,1365),(1062,1302)]:plaza(P(u,v),8.,8.,NORTH)
