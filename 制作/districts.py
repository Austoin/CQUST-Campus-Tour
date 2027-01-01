"""Districts in the school plan; locations are traced in its pixel grid.
The map keeps the original tour IDs, independent of official legend ordering.
"""
from special import *
from library import library
def academics():
    prototypes()
    district(1,'图书馆',(732,1586),(732,1671))
    o=P(732,1586)
    data['places'][0][4:6]=V(o,0.,44.,NORTH)
    register('01_Library',o,52,22,NORTH,24.11,'library',7)
    library(o,52,22,7,NORTH)
    district(2,'教学主楼',(697,1397),(704,1479))
    # Paired east and west classroom wings with open cross-court links.
    for label,x,z,w,fl in [('A',514,1463,57,5),('B',512,1396,56,5),('C',704,1434,91,5),('D',674,1356,111,6)]:
        b=Wing(label,(x,z),w,15.,fl,0,'Class','Flat',white,'教学主楼  '+label,'class',3.82,back='Ribbon')
        for k in (-1,1):
            stairscreen(b,k*(w*.5-4.1))
            b.part(k*(w*.5-3.),0,.684,16.83,.12,b.h+.54,ivory)
    Wing('East',(807,1437),13.,11.8,3,0,'Curtain','Bare',white,base=3.82)
    Wing('Auditorium',(848,1436),26.4,11.,2,0,'Ribbon','Trellis',ivory,'报告厅','class')
    drum('Rotunda',(825,1346),10.,4)
    Wing('Forum',(586,1393),16.,14.4,5,0,'Curtain','Bare',ivory,'教学主楼','admin',3.82)
    for u,v,w,z in [(472,1410,472,1449),(570,1411,570,1449),(586,1379,586,1370),
                    (632,1370,632,1420),(785,1370,785,1420),(778,1355,808,1355),(601,1400,618,1423),
                    (682,1370,682,1420)]:
        walkbridge(P(u,v),P(w,z),3.82,4.1,3)
    plaza(P(672,1399),214.,69.,NORTH)
    # Tree planters and courtyard benches arranged outside the walkways.
    for j in range(14):
        x=647+j*9.
        if 677<x<690:continue
        p=P(x,1391)
        cyl(p,1.46,.01,.36,'cec6b6',10,1.39)
        data['trees'].append([*p,j%3,.76,j*.8])
        bound(p,2.41,2.41,NORTH,.37)
        if j%3==0:seating(P(x,1396),NORTH)

def west():
    district(4,'博闻楼',(260,1737),(266,1719))
    b=Wing('Lecture',(299,1695),65.,15.5,6,0,'Curtain','Garden',white,'博闻楼','class',3.92,ends='Curtain')
    for k in [-1,1]:
        b.part(k*30.,0,1.27,16.54,0,b.h+.21,white)
        stairscreen(b,k*17,2.03)
    b=Wing('West',(198,1742),46.,24.,6,-90,'Fin','Garden',ivory,'博闻楼 西区','class',3.92,back='Class')
    a=Wing('South',(325,1791),67.,17.3,4,180,'Fin','Garden',white,base=4.2,step=3.91,back='Class')
    Wing('Hall',(382,1765),19.,9.,2,180,'Curtain','Garden',white,step=4.22)
    b.sign('校史馆    ·    档案馆',12.8,12.926,5.93,.79,'efcf97')
    a.sign('学 术 报 告 厅',-5.,9.123,7.51,.81,'fff3cf')
    walkbridge(P(221,1772),P(262,1791),4.2,11.,4)
    walkbridge(P(220,1701),P(238,1693),3.94,6.,4)
    plaza(P(273,1740),116,69,NORTH)
    for v in range(6):
        p=P(326+v*2,1735+v*4)
        box(p,20.-v*1.45,1.67,-.014,.245,'cfcebe',NORTH,'80a45e')
        bound(p,20.-v*1.45,1.67,NORTH,.23)
    district(5,'逸夫楼',(324,1907),(325,1930))
    Wing('South',(325,1944),67.,12.3,5,180,'Ribbon','Trellis',ivory,'逸夫楼','class',3.66,accent='c48e69')
    Wing('North',(325,1854),67.,12.,5,0,'Class','Flat',ivory,'逸夫楼 北楼','lab')
    for j in (-1,1):
        u=325+j*52
        Wing('Lab'+str(j+2),(u,1899),32.8,12.1,5,90*j,'Curtain','Bare',ivory,back='Class')
    plaza(P(325,1900),49,32,NORTH)
    for s,num,label in [(-1,6,'厚德楼'),(1,7,'博学楼')]:
        x=732+s*176
        district(num,label,(x,1873),(x,1942))
        # Two parallel wings with landscaped courts. The stepped glass gateways face the central avenue.
        for code,v in [('A',1907),('B',1838)]:
            b=Wing(code,(x,v),97.,15.,5,0,'Class','Flat',ivory,label+'  '+code,'class',3.82,back='Ribbon')
            for k in [-1,1]:
                b.part(k*36.4,.07,.91,16.69,.11,b.h+.3,'d3bfaa')
                stairscreen(b,k*38.8)
            if code=='A':
                for k in range(11):
                    b.part(-s*42.83,7.71+k*.028,6.33-.24*k,.29,1.02+k*.53,.36,'b88c63' if k%2 else 'e8caa1')
                b.sign(label,-s*42.83,8.29,4.09,.91,'804239')
        b=Wing('Lobby',(x-118*s,1853),21.8,17.,5,90*s,'Curtain','Trellis',white,label,'admin',3.82)
        b.part(0,8.74,19.86,.29,4.7,.86,ivory)
        b.sign('重 庆 科 技 大 学',0,8.946,5.185,.54,'89523a')
        for u in [x-84*s,x+73*s]:walkbridge(P(u,1852),P(u,1893),3.82,5.13,4)
        walkbridge(P(x-s*117,1874),P(x-s*92,1904),3.82,6.,3)
        plaza(P(x,1873),107.,23.,NORTH)
        for k in (-1,1):
            p=P(x+k*36,1873)
            box(p,23.,6.,-.01,.36,'cebc9f',NORTH,'86a64f')
            bound(p,23.,6.,NORTH,.36)
            for j in range(5):data['trees'].append([*V(p,(j-2)*4.6,0,NORTH),1 if j%2 else 6,.83,j])
            seating(V(p,0,4.02,NORTH),NORTH)

def east():
    district(8,'砺志楼',(1292,1925),(1337,1962))
    b=Wing('South',(1340,1933),77.,18.,5,0,'Lab','Trellis','efd9ba','砺志楼','class',3.79,accent='df985b',back='Class')
    a=Wing('West',(1282,1866),49.3,17.,5,90,'Lab','Trellis','f6dec4','砺志楼 西翼','lab',3.79,accent='df985b')
    for m in (a,b):
        stairscreen(m,m.w*.5-2.81,5.3)
        for j in range(m.n):
            m.part(0,m.d*.5+.46,m.w-.25,.32,(j+1)*3.79-.68,.65,'e6a160')
    district(9,'实训车间',(1380,1810),(1382,1869))
    factory('Machining',(1380,1778),63.,15.8,'金工实习车间','a1b3b9')
    factory('Assembly',(1380,1834),63.,17.2,'设备安装实训车间','a74e42',height=9.1)
    district(10,'笃行楼',(1377,1687),(1376,1732))
    # The published 52.8 m height includes the parapet and roof frame.
    b=Wing('Tower',(1376,1686),69.4,23.6,13,0,'Frame','Bare',white,'笃行楼','lab',(52.8-.747)/13,back='Curtain',ends='Pixel')
    for s in (-1,1):
        b.part(s*32.,0,4.21,25.97,.02,51.93,'e9e6da')
        for j in range(13):
            b.part(s*32.,13.019,1.26,.18,1.3+j*b.step,1.29,charcoal)
            b.part(s*32.,13.02,.063,.22,1.28+j*b.step,1.38,metal)
        b.part(s*34.94,-7.4,.34,8.92,.07,51.21,'386789')
        for j in range(13):
            b.part(s*35.141,-7.4,.084,8.96,.18+j*b.step,.131,metal)
        for j in range(6):b.part(s*35.14,-11.48+j*1.56,.081,.093,.18,51.34,metal)
    b.part(0,-10.23,69.,2.51,52.56,.24,'dfe0da')
    b.part(0,-7.05,69.,.29,52.56,.24,ivory)
    for j in range(-14,15):b.part(j*2.36,-8.72,.256,4.23,52.39,.34,white)
    b.sign('笃 行 楼',-31.94,13.173,5.06,.91,'5e5c53')
    a=Wing('Annex',(1286,1705),60.,14.4,6,90,'Lab','Flat',ivory,'笃行楼 副楼','lab',3.94)
    for i in [-2,-1,0,1,2]:orange(a,11.*i,2.88,10.,12.92 if i%2 else 16.82)
    walkbridge(P(1297,1673),P(1313,1675),4.,6.,4)
    district(11,'知行楼',(1126,1876),(1126,1940))
    b=Wing('North',(1074,1839),44.2,16.2,5,0,'Ribbon','Garden',white,'知行楼  A','lab',4.,ends='Curtain')
    a=Wing('South',(1131,1909),95.6,16.2,5,0,'Class','Garden',white,'知行楼','class',4.,back='Ribbon')
    for i in [-3,-2,-1,1,2,3]:orange(a,i*11.,8.,11.,7.98)
    a.part(-41.,0,13.,17.4,4.,15.89,'375865')
    for j in range(4):a.part(-41.,0,13.2,17.86,3.97+j*4.,.23,metal)
    b=Wing('East',(1205,1855),39.2,14.7,5,90,'Ribbon','Garden',white,back='Class',step=4.)
    Wing('Core',(1112,1873),18.9,13.8,5,90,'Curtain','Garden',white,step=4.)
    Wing('West',(1044,1872),17.65,12.2,5,-90,'Class','Garden',ivory,step=4.)
    walkbridge(P(1113,1844),P(1189,1844),4.,6.0,4)
    plaza(P(1124,1872),101.,24.,NORTH)
    for i in range(7):
        p=P(1141+i*5,1868)
        box(p,1.5,13.2,4.,.44,ivory,NORTH+.2)
        cyl(V(p,0,6.,NORTH),.11,.01,4.,metal)
        bound(V(p,0,6.,NORTH),.22,.22,NORTH,4.)
    district(12,'办公楼',(1024,1579),(978,1576),90)
    a=Wing('Administration',(1020,1576),45.,16.,5,90,'Dark','Slate',ivory,'办公楼','office',3.84,back='Class')
    for j in (-1,1):a.part(j*19.56,0,3.8,18.416,0,19.32,ivory)
    b=Wing('Conference',(1084,1514),54.,12.,3,0,'Ribbon','Slate',white,'会议中心','admin',3.94,back='Dark')
    walkbridge(P(1020,1534),P(1036,1519),3.85,5.4,2)
    plaza(P(999,1573),18.,51.,NORTH)

def accommodation():
    district(13,'和园公寓',(1318,1302),(1292,1221),-33)
    for i,(x,v,angle,w,fl) in enumerate([
        (1265,1140,62,58.,7),(1325,1114,62,57.,7),(1236,1293,0,43.,7),
        (1225,1363,-12,51.,7),(1257,1432,-25,51.,7),(1294,1490,-32,50.,7),
        (1439,1243,12,78.,7),(1428,1306,12,79.,7),(1410,1386,11,78.,7)]):
        b=Wing('He_%02d'%(i+1),(x,v),w,13.6,fl,angle,'Tile','Red',ivory,'和园  %02d 舍'%(i+1),'dorm',3.15,accent='ad6748',back='Class')
        for s in [-1,1]:stairscreen(b,s*(w*.5-2.08),2.64)
    for k,(x,v) in enumerate([(1432,1275),(1469,1283),(1398,1268)]):
        walkbridge(P(x+4,v-20),P(x-4,v+20),3.2,6.,5)
    Wing('He_10',(1238,1239),35.,12.,11,0,'Tile','Red',white,'和园  10 舍','dorm',3.15,back='Loft')
    district(14,'和园食堂',(1414,1094),(1420,1161),0)
    drum('Lakeside',(1418,1087),21.,3,'436675',4.3)
    b=Wing('Dining',(1420,1139),39.,10.7,3,0,'Curtain','Flat',white,'和园食堂','canteen',4.31,accent='e68845')
    for j in range(4):b.part(-15.,4.,6.23,4.,j*3.85,.62,'e79953')
    # Lake-facing signage reads from the north.
    nameplate('和 园 食 堂',P(1418,1046),10.31,NORTH+pi,.91,'e0905d')
    district(15,'学术交流中心',(1540,1081),(1525,1161))
    for label,x,v,w,turn in [('East',1570,1082,49.,14+90),('West',1502,1083,43.,90),('Rear',1540,1024,55.,0),('Entry',1522,1137,34.,0)]:
        entry=label=='Entry'
        b=Wing(label,(x,v),w,10.4,5 if entry else 6,turn,'Curtain' if entry else 'Class','Flat',white,'学术交流中心' if entry else '','hotel' if entry else '',3.76)
        if entry:pergola(b,0,0,30,8,b.h+.1)
    plaza(P(1532,1080),26.,44.,NORTH)
    district(16,'东区住宅',(1482,595),(1441,611),50)
    for j,(x,v,t) in enumerate([(1317,417,0),(1416,417,0),(1420,340,0),(1496,284,0),(1568,343,0),(1615,419,9),(1697,456,0),
            (1301,486,0),(1398,487,0),(1692,536,18),(1680,609,15),(1664,685,17),(1646,757,17),(1627,827,17)]):
        # Three projecting bays around a compact lift shaft form the high-rise floor plan.
        n=[16,18,21,15,17][j%5]
        b=Wing('Tower_%02d'%(j+1),(x,v),21.8,13.,n,t,'Loft','Flat','e4e1da',step=3.01,back='Class',ends='Stair',accent='c5ae8c')
        for k in [-1,1]:
            b.part(k*7.,-7.5,7.16,3.33,0,b.h-.12,'d8c4ac')
            for l in range(n):
                inst('Kit_Stair1',b.p(k*7.,-9.19),3.01*l,b.a+pi,1.64,.825)
            bound(b.p(k*7.,-7.5),7.16,3.33,b.a,b.h)
        b.part(0,8.,5.76,5.5,0,b.h+1.,ivory)
        for l in range(n):
            inst('Kit_Class0',b.p(0,10.76),3.01*l,b.a,1.03,.81)
        bound(b.p(0,8.),5.76,5.5,b.a,b.h)
        keep.append(Polygon(rect(b.o,24.,22.,b.a)))
    villas=[(1058,613,53,23),(1088,670,53,26),(1127,720,53,26),(1157,773,53,26),(1200,824,41,22),
            (1253,864,20,22),(1321,883,7,32),(1399,886,0,28),(1110,593,54,32),(1158,655,54,32),
            (1205,718,54,27),(1248,776,39,23),(1309,815,19,31),(1382,825,0,19),
            (1159,522,0,38),(1181,603,67,35),(1222,675,50,29),(1281,744,23,34),(1362,783,13,35),
            (1462,793,46,28),(1471,546,-6,52),(1487,592,-6,32),(1505,638,5,31),(1504,694,5,29),
            (1498,746,25,33),(1582,537,-9,35),(1582,580,-7,32),(1581,635,0,19),(1578,680,0,18),
            (1570,755,13,19),(1561,784,15,11)]
    for j,(x,v,t,w) in enumerate(villas):
        b=Wing('Court_%02d'%(j+1),(x,v),w,10.,[5,6,7][j%3],t,'Residence' if j%2 else 'Ribbon','Bare','eae6df',
               step=3.,back='Class',accent='d3b497')
        stairscreen(b,0,2.7)
    Wing('Club',(1515,410),26.,18.,3,20,'Curtain','Slate',white,'东区服务中心','office')
    Wing('Services',(1568,898),61.,17.,4,0,'Ribbon','Flat',ivory,'东区服务楼','office')
    district(17,'研究生公寓',(793,790),(821,834),-35)
    b=Wing('Graduate',(797,792),95.,15.,15,-35,'Loft','Flat',white,'研究生公寓','dorm',3.12,back='Class',accent='ddb67b')
    for k in (-1,1):
        x=k*22.79
        b.part(x,7.95,5.12,2.1,.083,b.h+.245,'dba976')
        for j in range(15):b.part(x,9.04,1.365,.14,1.04+j*3.12,1.21,'436071')
        bound(b.p(x,8.5),5.22,2.1,b.a,b.h)
        A=(*b.p(x,9.4),b.h+3.6)
        for s in (-1,1):
            q=(*b.p(x+s*5.21,9.4),b.h+.46)
            face([q,A,(*b.p(x,-3.1),b.h+3.6),(*b.p(x+s*5.21,-3.1),b.h+.46)],'934b42')
            twig(q,A,.236,white)
        face([A,(*b.p(x-5.2,9.4),b.h+.46),(*b.p(x+5.2,9.4),b.h+.46)],ivory)
        b.part(x,9.513,3.48,.121,b.h+.584,1.036,'76a4b8')
    b.part(0,8.53,8.89,2.,3.711,b.h-3.7,'314653')
    for j in range(1,15):b.part(0,8.79,9.001,2.41,j*3.12+.613,.61,'decbaa')
def services():
    district(21,'校医院',(658,873),(673,895),-35)
    b=Wing('Clinic',(657,870),41.,12.4,4,-35,'Ribbon','Flat',white,'校医院','clinic')
    for u,v in [(2.23,.62),(.62,2.23)]:b.part(-18.,6.78,u,.17,11.3-.5*v,v,'bb3943')
    district(22,'容园食堂',(750,1003),(701,1051),55)
    refectory((752,1003),90.,32.,55,'容园食堂',True)
    district(24,'容园公寓',(514,1102),(544,1155),-35)
    for j,(x,v,w) in enumerate([(353,1175,104),(389,1227,92),(547,1040,108),(581,1089,94),(628,1151,106),(661,1196,106)]):
        b=Wing('Rong_%02d'%(j+1),(x,v),w,14.1,7,-35,'Residence','Slate',white,'容园  %02d 舍'%(j+1),'dorm',3.13,amber,back='Tile')
        for k in (-1,1):
            stairscreen(b,k*(w*.5-2.37),4.2)
            stairscreen(b,k*w*.24,2.65)
    for u,v in [(353,1175),(547,1040),(628,1151)]:
        a=NORTH-radians(35)
        for x in [-22,22]:walkbridge(V(P(u,v),x,7.,a),V(P(u,v),x,26.,a),3.18,6.,5)
    district(25,'学生活动中心',(482,1260),(510,1292))
    o=drum('Theatre',(484,1261),13.32,3,'c67c50',4.4)
    b=Wing('Club',(515,1239),22.,9.2,3,-125,'Curtain','Flat',white,'学生活动中心','admin',4.2)
    district(26,'石油工程实训基地',(1185,1698),(1185,1731))
    b=Wing('Training',(1190,1697),37.1,21.,3,0,'Ribbon','Flat','e5e5de','石油工程实训基地','lab',4.41)
    plaza(P(1180,1758),53.,33.,NORTH)
    for i in range(3):
        p=P(1148+i*31,1766)
        cyl(p,4.1,0,5.24,'d1d7d4',22)
        bound(p,7.914,7.91,NORTH,5.45)
        for y in [.51,2.1,4.67,5.25]:cyl(p,4.167,y,.109,'b35c43',22)
        cyl(p,4.08,5.316,.76,'c4caca',24,1.06)
        cyl(p,1.23,6.077,.244,'9ca9aa')
        cyl(V(p,0,-4.35,NORTH),.165,.01,6.82,metal)
        nameplate('0'+str(i+1),V(p,0,4.15,NORTH),3.35,NORTH,1.17,'a34736')
    p=P(1223,1766)
    for k in range(9):
        lo=rect(p,5.9-.57*k,5.9-.57*k,NORTH)
        hi=rect(p,5.33-.57*k,5.33-.57*k,NORTH)
        c='b4392a' if k in (2,3,6,7,8) else 'ececdf'
        for i in range(4):
            twig((*lo[i],k*2.4),(*hi[i],(k+1)*2.4),.134,c)
            twig((*lo[i],k*2.4),(*hi[i-1],(k+1)*2.4),.084,c)
            bar(lo[i],lo[i-1],.15,k*2.4,.16,c)
    box(p,3.5,3.5,21.6,.45,'c34534',NORTH)
    bound(p,5.35,5.35,NORTH,5.)
    district(27,'实验室群',(1034,1726),(1030,1761))
    b=Wing('Hydrate',(1022,1719),40.,18.,2,0,'Wall','Flat','e5d3a4','天然气水合物实验室','lab',4.53)
    b.part(0,-1,28.,13.,9.6,5.9,'858e93')
    b.part(0,-1,28.6,13.5,15.51,.49,'aab6bb')
    b.sign('海洋天然气水合物全国重点实验室',0,5.646,14.25,.89,'9b3033')
    for k in (-1,1):
        b.part(k*11.51,9.13,16.7,.21,0,1.32,charcoal)
        for l in range(40):b.part(9.7*k,9.22,1.19,.28,1.37+.17*l,.133,'47545b')
    Wing('GAGD',(1109,1750),35.5,10.,2,90,'Stair','Bare','dbdfdc','GAGD 实验室','lab',4.18)
    district(28,'科技大厦',(1660,303),(1628,335),43)
    b=Wing('Innovation',(1668,307),51.,19.,14,45,'Curtain','Trellis',ivory,'科技大厦','office',3.8)
    for x in (-21.3,-13.5,9.1,18.4):b.part(x,9.91,1.73,1.03,.02,b.h,ivory)
    drum('Annex',(1594,269),10.,4)
    district(29,'东区服务用房',(1481,1541),(1423,1537),-90)
    # Service strip adjoining the garden.
    Wing('Service',(1476,1541),75.,11.,2,90,'Ribbon','Bare',ivory,'东区服务用房','office')
    district(30,'东南实验室',(1436,1931),(1460,1925),-90)
    b=factory('Control',(1436,1926),26.,15.7,'东南实验室','94a9b2',-90,6.7)
    p=P(1424,1888)
    for k in range(6):cyl(V(p,1.625,0,k*pi/3),.147,0,6.42,metal)
    cyl(p,4.11,5.26,4.52,'cdd5d7',28)
    cyl(p,4.27,9.74,.32,ivory,28)
    bound(p,4.,4.,NORTH,6.)
    district(31,'众创空间',(125,1953),(152,1930),180)
    Wing('Maker',(151,1951),61.,10.5,2,180,'Fin','Bare',ivory,'众创空间','shop')
    district(32,'结构实验室',(226,1938),(222,1910),180)
    factory('Structure',(222,1940),26.,11.,'结构实验室','94a5ac',90)
    district(33,'结构风洞实验室',(138,1252),(169,1273),-35)
    factory('Wind',(139,1255),27.4,14.,'结构风洞实验室','a9b4b5',-35,8.2)
