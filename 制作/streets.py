"""Small-scale campus details including parking courts and street markings."""
from architecture import *
import library
def roadsides():
    # Reuse the library's car model in the parking courts. The court is clear of entrances.
    group('Parking')
    orig,ang=library.origin,library.angle0
    for u,v,n,turn in [(635,1481,6,0),(786,1481,6,0),(1070,1469,7,0),(1434,1192,8,7),
                       (163,1668,7,0),(486,1319,8,0),(1460,932,7,90),(966,1716,5,90),
                       (1055,1710,4,90),(612,1637,4,90),(829,1635,4,90),(878,1820,7,0),
                       (546,1820,7,0),(1321,1629,9,0),(1343,1728,5,0),(1421,1728,5,0),
                       (848,1066,6,55),(994,919,6,90),(843,973,5,90),(1264,1285,3,90)]:
        o=P(u,v);a=NORTH+radians(turn)
        library.origin=o;library.angle0=a
        for j in range(n):
            x=(j-(n-1)*.5)*2.76
            p=V(o,x,0,a)
            pad=Polygon(rect(p,2.76,5.8,a))
            if any(q.distance(pad)<1.1 for q in built) or water.intersects(pad):continue
            if any(q.intersection(pad).area>.78 for q in paths[0]):continue
            if any(LineString([h[1:3],h[4:6]]).distance(pad)<3.2 for h in data['halls']):continue
            if any(Point(t[4:6]).distance(pad)<3.1 for t in data['places']):continue
            if any(Polygon(f).intersects(pad) for f in data['fields']):continue
            plaza(p,2.88,6.01,a)
            slab(rect(p,2.74,5.38,a),-.009,'889193')
            for k in (-1,1):
                slab(rect(V(p,k*1.34,0,a),.078,5.31,a),-.004,'f4eee0')
                box(V(p,.57*k,-2.3,a),.62,.123,.0,.14,'515155',a,'debc6e')
            if (j+u)%4!=0:library.sedan(x,0.,1 if j%3 else -1,0.)
    library.origin,library.angle0=orig,ang
    group('Street_furniture')
    roads=unary_union(paths[0])
    # Paint pedestrian crossings along each major path rather than overlaying stacked road meshes.
    for u,v,turn,w in [(733,1771,0,11),(764,1804,90,6),(700,1804,90,6),(424,1621,0,5.25),
                       (571,1654,90,6.),(605,1530,0,3.9),(425,1528,0,4.8),(1250,1805,90,6.),
                       (1326,1747,90,3.93),(1294,1006,72,4.),(1470,972,0,4.9),
                       (976,994,0,3.9),(131,1654,90,6.45),(113,1596,0,4.6),(1464,1147,0,4.7)]:
        for i in range(-4,5):
            p=V(P(u,v),0,i*.592,NORTH+radians(turn))
            geo(Polygon(rect(p,w,.292,NORTH+radians(turn))).intersection(roads),-.004,'f9f5e6')
    for s in [-1,1]:
        for j in range(21):
            d0=V(P(732,1733),.16*s,j*4.35,NORTH)
            slab(rect(d0,.112,2.69,NORTH),-.003,'f5db90')
    for path,width,mode in data['paths']:
        if mode==1:continue
        line=LineString(path)
        if mode==2:
            for sep,col in [(.16,'f3d174'),(-.16,'f3d174'),(6.89,'eee9d9'),(-6.89,'eee9d9')]:
                geo(line.offset_curve(sep).buffer(.063),-.029,col)
            for i in np.arange(.5,line.length-3.,6.):
                p=line.interpolate(i).coords[0];q=line.interpolate(i+2.).coords[0]
                for k in [-1,1]:
                    slab(rect(V(p,1.,3.46*k,angle(p,q)),2.35,.089,angle(p,q)),-.029,'eee9d9')
        if width<5.1 or line.length<48:continue
        for i in np.arange(17.,line.length-7.,29.):
            p=line.interpolate(i).coords[0];q=line.interpolate(i+1.).coords[0]
            a=angle(p,q)
            for k in (-1,1):
                loc=V(p,0,k*(width*.5+.715),a)
                pt=Point(loc)
                if min([pt.distance(roads),pt.distance(water)])<.48:continue
                if not campus.contains(pt) or any(pt.distance(g)<3.1 for g in built):continue
                if any(pt.distance(Point(t[4:6]))<2.91 for t in data['places']):continue
                if any(pt.distance(LineString([h[1:3],h[4:6]]))<2.35 for h in data['halls']):continue
                if any(Polygon(f).distance(pt)<1.61 for f in data['fields']):continue
                if pt.distance(Point(orig))<53. or pt.distance(Point(P(732,1936)))<49.:continue
                cyl(loc,.175,0,.49,'475660',7,.105)
                cyl(loc,.096,.45,6.06,'5d7077',7,.065)
                arm=V(loc,0,-1.64*k,a)
                twig((*loc,5.88),(*arm,6.68),.066,'78888a',6)
                box(arm,.355,.844,6.61,.145,'65767a',a)
                box(arm,.315,.814,6.54,.083,'fff4d3',a)
                bound(loc,.19,.19,a,6.3)
                keep.append(pt.buffer(.59))
    # Context massing beyond the public roads, excluded from game navigation.
    group('Skyline')
    rnd=random.Random(5024)
    for edge in range(3):
        for i in range(33):
            uv=[(i*53,2106+rnd.uniform(0,120)),(1893+rnd.uniform(0,136),i*60),(-101-rnd.uniform(0,91),i*60)][edge]
            h=rnd.randrange(9,24)
            o=P(*uv)
            if distance(o,data['extent'][:2])>840.:continue
            w=rnd.uniform(15.,24.)
            tone=rnd.choice(['bbbdb8','a8b2b5','b5b8b4'])
            box(o,w,13.8,0,h*3.15,tone,NORTH)
            for j in range(h):
                box(o,w+.18,14.03,j*3.15+1.,1.7,'718691',NORTH)
            for j in (-.414,-.212,.048,.328):box(V(o,w*j,0,NORTH),1.41,14.38,0,h*3.15+.38,tone,NORTH)
            box(o,w*.29,7.,h*3.15,2.38,tone,NORTH)
