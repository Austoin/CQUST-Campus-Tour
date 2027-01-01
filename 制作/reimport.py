"""Blender background test. No changes are saved."""
import bpy, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(root/'游戏/Sakura.glb'))
rig=next(x for x in bpy.data.objects if x.type=="ARMATURE")
print("Added objects",[(m.name,m.name in bpy.context.scene.objects,len([b for b in rig.pose.bones if b.custom_shape==m])) for m in bpy.data.objects])
display_shapes={b.custom_shape for b in rig.pose.bones if b.custom_shape}
meshes=[m for m in bpy.context.scene.objects if m.type=='MESH' and m not in display_shapes]
print("Skeleton",rig.name,len(rig.data.bones))
print("Meshes",[(m.name,len(m.data.vertices),len(m.data.color_attributes)) for m in meshes])
names=[a.name for a in bpy.data.actions]
print("Actions",names)
assert all(any(n in a for a in names) for n in ("Idle","Jump","Land","Walk","Run","Fall","Wave"))
assert len(rig.data.bones)==53 and len(meshes)==7
keys=[k.name for m in meshes if m.data.shape_keys for k in m.data.shape_keys.key_blocks]
print("Face",keys)
assert {"Smile","Blink"}.issubset(keys)
assert all(m.data.color_attributes for m in meshes)
print("REIMPORT PASSED")
