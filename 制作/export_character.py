"""Open the fitted, animated working file, audit endpoints and export to Godot."""
import bpy, math, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
r=bpy.data.objects['Sakura_Rig']
shoe=bpy.data.objects['Sakura_Boots']
stats={}
for a in bpy.data.actions:
    r.animation_data.action=a
    last=int(a.frame_range[1])
    heights=[]
    heels=[]
    for f in range(last+1):
        s.frame_set(f)
        vs=shoe.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices
        heights.append(round(min(v.co.z for v in vs)*1000,2))
        heels.append(tuple(r.pose.bones["Ankle.L"].head))
        if f==0: initial=[p.matrix.copy() for p in r.pose.bones]
    err=max((p.head-q.translation).length for p,q in zip(r.pose.bones,initial))
    drift=[]
    if a.name in ('Walk','Run'):
        stride=1.30 if a.name=='Walk' else 3.0
        i0,i1=(6,23) if a.name=='Walk' else (2,4)
        drift=[(heels[i][1]-heels[i0][1]-(i-i0)*stride/last)*1000 for i in range(i0,i1+1)]
    stats[a.name]=dict(frames=last,fps=s.render.fps,lowest_mm=min(heights),highest_mm=max(heights),loop_mm=round(err*1000,3),stance_error_mm=round(max(map(abs,drift),default=0),3),clearance_mm=heights)
    print(a.name, str(stats[a.name])[:142])
(root/'展示'/'contacts.json').write_text(json.dumps(stats,indent=2))
r.animation_data.action=bpy.data.actions['Idle']
s.frame_end=239
s.frame_set(0)
for ob in s.objects:ob.select_set(True)
bpy.context.view_layer.objects.active=r
print(bpy.ops.export_scene.gltf(filepath=str(root/'游戏'/'Sakura.glb'),export_format='GLB',export_vertex_color='NAME',export_vertex_color_name='Tint',export_animation_mode='ACTIONS',export_frame_range=False,export_force_sampling=True,export_optimize_animation_size=False,export_morph=True,export_morph_animation=False,export_anim_single_armature=True,export_yup=True))
