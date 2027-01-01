"""Open CQUST_Library.blend in Blender background mode for this check."""
from pathlib import Path
import bpy,json
root=Path(__file__).resolve().parents[1]
scene=bpy.context.scene
assert Path(bpy.data.filepath).resolve()==(root/'CQUST_Library.blend').resolve()
model=bpy.data.collections['01  |  图书馆']
info=json.loads((root/'游戏/map.json').read_text('utf-8'))['library']
heights=[round(max(p.co.z for p in bpy.data.objects['Library_Slab_'+str(i)].data.vertices),3) for i in range(1,8)]
shelves=[ob for ob in scene.objects if ob.name.startswith('Bookcase_')]
assert heights==info['heights'][1:]
assert len(shelves)==len(info['shelves'])==522
assert len({ob.data.name for ob in shelves})==3
for idx, (x,z,y,a,style,level) in enumerate(info['shelves']):
    shelf=bpy.data.objects['Bookcase_%d_%03d'%(level,idx)]
    assert abs(shelf.location.x-x)<.0002 and abs(shelf.location.z-y)<.0002 and abs(shelf.location.y+z)<.0002
    assert shelf.data.name=='LibShelf_%d'%style
assert all(ob.name.startswith(('Library_','LibShelf_','Bookcase_')) for ob in scene.objects if ob.type=='MESH')
garage=min(v.co.z for v in bpy.data.objects['Library_B1_Parking'].data.vertices)
assert garage<info['heights'][0]<0
checks={'file':Path(bpy.data.filepath).name,'blender':bpy.app.version_string,'heights_m':info['heights'],'shelves':len(shelves),'groups':{col.name:len(col.objects) for col in model.children},'cameras':[ob.name for ob in scene.objects if ob.type=='CAMERA'],'mesh_count':sum(ob.type=='MESH' for ob in scene.objects)}
assert len(checks['cameras'])==4
(root/'展示/图书馆核查.json').write_text(json.dumps(checks,indent=2,ensure_ascii=False),'utf8')
print('LIBRARY OK',checks)
