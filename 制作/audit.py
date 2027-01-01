"""Review every approach vector and site footprint before exporting."""
from check_routes import *
from shapely.geometry import LineString
r=[LineString(s).buffer(w*.5) for s,w,k in m['paths'] if k==0]
roads=sh.union_all(r)
walls=[Polygon(poly) for poly,kind in m['blocks']]
print('extent',m['extent'],'bays',sum(map(len,m['kits'].values())),'buildings',len(walls))
for (name,n,*_),g in zip(m['sites'],walls):
    hit=g.intersection(roads).area
    water=sum(g.intersection(Polygon(p)).area for p in m['lakes'])
    if hit>1.0 or water>.1 or not Polygon(m['outline']).contains(g):
        print(name,'road',round(hit,1),'water',round(water,1),'outside',round(g.difference(Polygon(m['outline'])).area,1))
for g in m['halls']:
    ln=LineString([g[1:3],g[4:6]])
    if not part.covers(ln):
        print('Approach',g[0],'obstructed',round(ln.difference(part).length,2))
print('Map overlap')
for i,a in enumerate(m['places']):
    for b in m['places'][:i]:
        delta=Point(a[2:4]).distance(Point(b[2:4]))*min(680/m['extent'][2],630/m['extent'][3])
        if delta<29.:print(a[1],b[1],round(delta,2))
for idx,loc in enumerate(m['halls']):
    a=Point(loc[1:3]);b=Point(loc[4:6])
    if not part.contains(a) or not part.contains(b):print('Blocked entrance',loc[0])
