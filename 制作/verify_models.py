"""Background-only audit of saved, independently opened .blend deliverables."""
from pathlib import Path
import json, bpy, math
assert bpy.app.background
root=Path(__file__).resolve().parents[1]
info=json.loads((root/'游戏/map.json').read_text(encoding='utf8'))
rows=[]
for n,label,*_ in info['places']:
    path=root/('CQUST_Library.blend' if n==1 else f'分栋模型/{n:02d}_{label}.blend')
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=True,use_scripts=False)
    scene=bpy.context.scene
    assert scene.camera is not None and label in scene.name,scene.name
    viewports=[area.spaces.active for scr in bpy.data.screens for area in scr.areas if area.type=='VIEW_3D']
    assert any(v.shading.color_type=='VERTEX' and v.region_3d.view_perspective=='CAMERA' for v in viewports)
    meshes=[o for o in scene.objects if o.type=='MESH']
    assert meshes and all(o.data.color_attributes.get('Tint') for o in meshes)
    if n!=1:
        assert all(not o.name.startswith('B') or o.name.startswith('B%02d_'%n) for o in meshes)
    if n==10:
        height=max(x[2] for x in scene.objects['B10_Tower'].bound_box)
        assert abs(height-52.80)<.001
    tris=sum(len(o.data.polygons) for o in meshes)
    assert tris>100 and math.isfinite(tris)
    rows.append(f"PASS  {n:02d}   {label}   {len(meshes)} meshes  /  {tris} faces incl. linked data")
    print(rows[-1],flush=True)
assert len(rows)==33
bpy.ops.wm.open_mainfile(filepath=str(root/'CQUST_Campus.blend'),load_ui=True,use_scripts=False)
s=bpy.context.scene
assert s.camera and s.name.startswith("CQUST")
for n,label,*_ in info['places']:
    assert any(c.name.startswith('%02d '%n) and label in c.name for c in s.collection.children)
rows.append('PASS  CQUST_Campus.blend  '+str(len(s.objects))+' objects')
(root/'展示/Blender.txt').write_text('\n'.join(rows),encoding='utf8')
print(rows[-1],flush=True)
