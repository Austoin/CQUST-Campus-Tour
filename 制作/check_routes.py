"""Check the same 2D footprints as the game controller, with clearance for its swept capsule."""
import json,sys,math
import shapely as sh
from shapely.geometry import Polygon,Point
from pathlib import Path
root=Path(__file__).resolve().parents[1]
m=json.loads((root/'游戏/map.json').read_text('utf8'))
obstacles=[]
for x,z,w,d,a,h,y,kind in m["colliders"]:
    if y>=1.6:continue
    ring=[]
    for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        ring.append((x+i*w/2*math.cos(a)-j*d/2*math.sin(a),z+i*w/2*math.sin(a)+j*d/2*math.cos(a)))
    obstacles.append(Polygon(ring).buffer(.224,quad_segs=6))
for row in m["trees"]:
    obstacles.append(Point(row[:2]).buffer(.416,quad_segs=6))
free=Polygon(m['outline']).buffer(0).difference(sh.union_all(obstacles))
start=Point(m['gates'][0][1:3])
part=next(part for part in sh.get_parts(free) if part.covers(start))
sh.prepare(part)
targets=[(r[1],r[4:6]) for r in m['places']]+[(r[0],r[1:3]) for r in m['gates']]+[('铃'+str(k+1),r) for k,r in enumerate(m['bells'])]+[(n,m['landmarks'][n]) for n in ['湖心岛','通惠桥']]+[(r[0],r[1:3]) for r in m['halls']]
lines=[]
errors=[]
for n,pt in targets:
    p=Point(pt)
    ok=part.covers(p)
    lines.append(('PASS ' if ok else 'FAIL ')+n+'   '+str(pt)+'   clearance %+0.3f m'%(p.distance(part.boundary)*(1 if ok else -1)))
    if not ok:errors.append(lines[-1])
print(len(targets),'targets,',len(errors),'failures',errors)
# Check whether a lake may be entered through an accidental gap between shore barriers.
for row in m['lakes']:
    g=Polygon(row)
    print('water area / reachable (incl. bridges + island)',round(g.area),round(g.intersection(part).area))
(root/'展示/routes.txt').write_text('\n'.join(lines),'utf-8')
if errors:sys.exit(1)
