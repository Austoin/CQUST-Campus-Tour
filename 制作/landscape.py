from campus import *
def finish(protected,blocks):
    from details import leaf,twig,willows,rnd
    valid=campus.buffer(-1.75).difference(protected.buffer(1.3))
    sh.prepare(valid)
    trees={}
    def tree(p,r=1.):
        if not valid.contains(Point(p)):return
        k=(int((p[0]+300)//3.8),int((p[1]+300)//3.8))
        if any(distance(p,trees[(i,j)])<3.24 for i in range(k[0]-1,k[0]+2) for j in range(k[1]-1,k[1]+2) if (i,j) in trees):return
        trees[k]=p
        spring=min(distance(p,P(u,v)) for u,v in [(732,1785),(174,1877),(925,1440),(1068,1252),(526,1718),(728,1502),(1304,633)])
        blossom=(rng.random()<(.61 if spring<39 else .036))
        variant=rng.randrange(3)+(3 if blossom else 0)
        if water.distance(Point(p))<8.2 and rng.random()<.57:variant=7
        scale=r*rng.uniform(.74,1.31)
        data['trees'].append([*p,variant,scale,rng.random()*6.28])
    for path,w,mode in data['paths']:
        if mode==2:continue
        line=LineString(path)
        for s in (-1,1):
            for d in np.arange(2.,line.length-1,6.7):
                p=line.interpolate(d).coords[0]
                q=line.interpolate(d+.65).coords[0]
                tree(V(p,0,s*(w/2.+rng.uniform(2.6,3.3)),angle(p,q)))
    for i in range(39000):
        p=P(rng.uniform(64,1727),rng.uniform(226,1969))
        tree(p)
        if len(trees)>=4530:break
    print('Trees',len(trees))
    # Low rolling backdrop beyond the campus. Backdrop is never part of the traversable area.
    group('Hills')
    for layer in [0,1]:
        for j in range(46):
            t=(j+layer*.46)*2*pi/46
            d=max(distance(data["extent"][:2],p) for p in outline)+rng.uniform(151,202)+120*layer
            center=V(data["extent"][:2],d,0,t)
            radius=rng.uniform(84,129)
            h=rng.uniform(32,85)+52*layer
            colors=['729d89','83a89a','87ae9c'] if not layer else ['9fbdb6','90b6b0','abc5bc']
            rings=[]
            for r,y in [(1,-13),(.71,h*.48),(.34,h*.91),(.055,h)]:
                ring=[]
                for i in range(11):
                    a=i*2*pi/11
                    ring.append((*V(center,radius*r*rng.uniform(.84,1.13),0,a),y*rng.uniform(.89,1.04)))
                rings.append(ring)
            c=rng.choice(colors)
            for l,u in zip(rings,rings[1:]):
                for i in range(11):face([l[i],l[i-1],u[i-1],u[i]],c)
            face(list(reversed(rings[-1])),c)
    # Six instanced tree meshes. Baked directional colours on crown facets.
    for typ in range(7):
        group("Tree_%d"%typ)
        pal=[
            ('365E45','477D49','709846','97B451'),
            ('315A4A','39755A','569254','88B365'),
            ('476543','718B44','9FB849','B7CA5B'),
            ('AC5772','DA7893','EE9FB0','FFD3D9'),
            ('BA617A','D9849B','F1A5AF','F5CCCE'),
            ('AF5976','CD748B','F195B1','FFD8DF'),
            ('917128','C89A33','EBBA42','FFD76A')
        ][typ]
        h=[4.15,5.36,4.41,3.84,4.19,3.88,5.47][typ]
        bark=['614931','5e463a','725241'][typ%3]
        cyl((0,0),.245,-.066,.60,bark,8,.176)
        cyl((0,0),.176,.534,h-.55,bark,8,.073)
        for j in range(6):
            a=j*2.399+typ*1.31
            f=h-.62+.21*j
            p=V((0,0),rnd.uniform(1.,1.55),0,a)
            twig((0,0,h-1.94+.10*j),(*p,f+.22),.084,bark,5,.039)
            leaf(p,rnd.uniform(1.18,1.48),f-.78,rnd.uniform(2.07,2.50),pal[1 if j<3 else 2],7)
            p1=V(p,.93,.27,a)
            twig((*p,f),(*p1,f+.44),.065,bark,5,.019)
            leaf(p1,.68,f-.49,.97,pal[(0,2,1,2,1,2)[j]],6)
            leaf(V(p,.42,.23,a),.97,f+.64,1.48,pal[2 if j<3 else 3],6)
            leaf(V(p,.66,-.12,a),.74,f-.81,1.18,pal[1 if j<3 else 2],6)
        leaf((0,0),1.87,h+.82,2.31,pal[3],8)
        # Small lobes and leaf sprays break the angular crown edge at walking height.
        for j in range(48):
            a=2.399*j;r=rnd.uniform(1.97,2.79)
            t=V((0,0),r,0,a)
            y=h+rnd.uniform(-1.,2.16)
            c=pal[rnd.choice([1,2,2,3])]
            for k in [-1,1]:
                face([(*V(t,-.33,0,a),y+.12),(*V(t,0,k*.17,a),y+.24),(*V(t,.33,k*.12,a),y),(*t,y-.12)],c)
    willows()
    group('Shrubs')
    for p in list(trees.values()):
        if rnd.random()>.23:continue
        for i in range(3):
            q=V(p,rnd.uniform(.48,1.12),0,i*2.1+p[0])
            leaf(q,rnd.uniform(.45,.84),-.13,rnd.uniform(.58,.94),rnd.choice(['567942','769944','657e42','70923f']),6)
            if rnd.random()<.57:
                for k in range(3):
                    cyl(V(q,.21,0,k*2.09),.065,.39,.078,rnd.choice(['fff2b1','e9828d','edc878']),5,.105)
    # Move any landmark whose nominal reference position falls inside a wall onto a nearby path.
    forbidden=unary_union([Polygon(rect((x,y),w,d,a)) for x,y,w,d,a,h,b,k in data['colliders'] if k==1 and b<1.6]+[water.difference(bridges)])
    openland=campus.buffer(-.64).difference(forbidden.buffer(.61))
    for items,idx in [(data['places'],4),(data['gates'],1),(data['bells'],0)]:
        for row in items:
            orig=Point(row[idx:idx+2])
            if not openland.contains(orig):
                from shapely.ops import nearest_points
                new=nearest_points(orig,openland)[1]
                print('adjusted',row[0],round(new.distance(orig),2))
                if type(row)==tuple:
                    data['bells'][items.index(row)]=list(new.coords[0])
                else:row[idx:idx+2]=new.coords[0]
    from collections import Counter
    hits=[]
    for i,g in enumerate(built):
        for j,q in enumerate(built[:i]):
            if g.intersection(q).area>.35:hits.append((data['sites'][i][0],data['sites'][j][0],round(g.intersection(q).area,1)))
    print('Intersections',hits)
    print('Over water',[(data['sites'][i][0],round(p.intersection(water).area,1)) for i,p in enumerate(built) if p.intersects(water)])
    print('batches',len(batches),'triangles',sum(len(f) for v,f,c in batches.values()))
    def rounded(obj):
        if isinstance(obj,float):return round(obj,4)
        if isinstance(obj,(list,tuple)):return [rounded(x) for x in obj]
        if isinstance(obj,dict):return {k:rounded(v) for k,v in obj.items()}
        return obj
    (root/'游戏'/'map.json').write_text(json.dumps(rounded(data),ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    from bake_site import bake
    bake(data,root)
    arrays={}
    for n,(vs,fs,cs) in batches.items():
        arrays[n+'_v']=np.array(vs,np.float32)
        arrays[n+'_f']=np.array(fs,np.int32)
        arrays[n+'_c']=np.array(cs,np.uint32)
    np.savez(root/'制作/geometry.npz',**arrays)
