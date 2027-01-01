"""Blender scene assembly and shared game mesh export. Run with --factory-startup -b."""
from pathlib import Path
import bpy, json, math, re, sys, numpy as np
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
geo=np.load(root/'制作/geometry.npz')
info=json.loads((root/'游戏/map.json').read_text(encoding='utf-8'))
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.name="CQUST • 虎溪"
s.unit_settings.system='METRIC'
s.world=bpy.data.worlds.new("Spring")
s.world.color=(.53,.68,.77)
objects={}
def material(n):
    m=bpy.data.materials.new(n)
    m.use_nodes=True
    tree=m.node_tree
    bs=next(x for x in tree.nodes if x.type=='BSDF_PRINCIPLED')
    a=tree.nodes.new('ShaderNodeVertexColor')
    a.layer_name="Tint"
    a.location=(-430,180)
    tree.links.new(a.outputs[0],bs.inputs[0])
    bs.inputs['Roughness'].default_value=.86
    return m
paint=material('Campus')
for name in [n[:-2] for n in geo if n.endswith('_v')]:
    v=geo[name+'_v'];f=geo[name+'_f'];c=geo[name+'_c']
    if not len(v):continue
    geo_data=bpy.data.meshes.new(name)
    geo_data.from_pydata(v.tolist(),[],f.tolist())
    geo_data.update()
    colors=geo_data.color_attributes.new(name='Tint',type='FLOAT_COLOR',domain='POINT')
    color=np.ones((len(c),4),np.float32)
    for i in range(3):color[:,i]=((c>>(16-8*i))&255)/255.
    color[:,:3]=np.where(color[:,:3]>.04045,((color[:,:3]+.055)/1.055)**2.4,color[:,:3]/12.92)
    colors.data.foreach_set('color',color.ravel())
    geo_data.materials.append(paint)
    obj=bpy.data.objects.new(name,geo_data)
    s.collection.objects.link(obj)
    objects[name]=obj
print('Built',len(objects),'objects')
def is_lib(name):return name.startswith(('Library_', 'LibShelf_'))
def export(split):
    bpy.ops.object.select_all(action='DESELECT')
    for name,ob in objects.items():ob.select_set(is_lib(name)==split)
    fname='Library.glb' if split else 'Campus.glb'
    print(bpy.ops.export_scene.gltf(filepath=str(root/'游戏'/fname),use_selection=True,export_format='GLB',export_vertex_color='NAME',export_vertex_color_name='Tint',export_animations=False,export_yup=True))
export(False)
export(True)
if "--game-only" in sys.argv:sys.exit(0)
bpy.ops.object.select_all(action='DESELECT')
lib=bpy.data.collections.new('01  |  图书馆')
s.collection.children.link(lib)
modules={}
for idx,title in enumerate(['地下车库']+info['library']['names'][1:]+['立面与广场','标识','书架原型']):
    col=bpy.data.collections.new((('B1' if not idx else str(idx)+'F')+'  |  ' if idx<8 else '')+title)
    lib.children.link(col)
    modules[idx]=col
def module(name):
    if name.startswith('LibShelf'):return 10
    if name.startswith('Library_F') and name[9].isdigit():return int(name[9])
    if name.startswith('Library_Slab'):return int(name[-1])
    if name.startswith(('Library_B1','Library_Drive')):return 0
    return 8
for n,ob in objects.items():
    if is_lib(n):
        modules[module(n)].objects.link(ob)
        s.collection.objects.unlink(ob)
for k,(x,z,y,a,style,level) in enumerate(info['library']['shelves']):
    ob=bpy.data.objects.new('Bookcase_%d_%03d'%(level,k),objects['LibShelf_%d'%style].data)
    modules[level].objects.link(ob)
    ob.location=(x,-z,y)
    ob.rotation_euler.z=-a
for i in range(3):
    ob=objects['LibShelf_%d'%i];ob.hide_render=True;ob.hide_set(True)

districts={}
def district(n):
    if n not in districts:
        col=bpy.data.collections.new('%02d  |  '%n+info['groups'][str(n)])
        districts[n]=col
        s.collection.children.link(col)
    return districts[n]
for n,ob in objects.items():
    code=re.fullmatch(r'B(\d+)_.*|Track_detail_(\d+)',n)
    if code:
        district(int(code[1] or code[2])).objects.link(ob)
        s.collection.objects.unlink(ob)
    if n=='Skyline':ob.hide_render=True;ob.hide_set(True)
    if n.startswith('Kit_'):
        ob.hide_render=True;ob.hide_set(True)
kit_col={}
for typ,items in info['kits'].items():
    mesh=objects[typ].data
    for k,(n,x,z,y,a,sx,sy,sz) in enumerate(items):
        label=typ[4:-1] if typ[-1].isdigit() else typ[4:]
        if (n,label) not in kit_col:
            col=bpy.data.collections.new('%02d  '%n+label)
            district(n).children.link(col)
            kit_col[n,label]=col
        ob=bpy.data.objects.new('%02d_%s_%05d'%(n,typ[4:],k),mesh)
        kit_col[n,label].objects.link(ob)
        ob.location=(x,-z,y)
        ob.rotation_euler.z=-a
        ob.scale=(sx,sz,sy)
trees=bpy.data.collections.new('Grove | 行道树与庭园')
s.collection.children.link(trees)
for k,(x,z,num,size,angle) in enumerate(info['trees']):
    ob=bpy.data.objects.new('Grove_%04d'%k,objects['Tree_%d'%num].data)
    trees.objects.link(ob)
    ob.location=(x,-z,0)
    ob.scale=(size,)*3
    ob.rotation_euler.z=-angle
for i in range(8):
    ob=objects['Tree_%d'%i];ob.hide_render=True;ob.hide_set(True)
fontpath=Path('C:/Windows/Fonts/msyhbd.ttc')
if fontpath.exists():
    font=bpy.data.fonts.load(str(fontpath))
    lab=bpy.data.collections.new("Wayfinding | 立面字")
    s.collection.children.link(lab)
    for idx,(text,x,z,h,a,size,fg,bg,*meta) in enumerate(info['signs']):
        data=bpy.data.curves.new(text,'FONT')
        data.body=text;data.font=font
        data.align_x='CENTER';data.align_y='CENTER'
        data.size=size
        data.extrude=.009
        ob=bpy.data.objects.new(text,data)
        owner=lab if not meta else modules[meta[1] if meta[1]>=0 else 9]
        if str(idx) in info['owners']:owner=district(info['owners'][str(idx)])
        owner.objects.link(ob)
        ob.location=(x,-z,h)
        ob.rotation_euler=(math.pi/2+(meta[0] if meta else 0),0,-a)
        m=bpy.data.materials.get(fg) or bpy.data.materials.new(fg)
        m.diffuse_color=tuple((int(fg[i:i+2],16)/255.)**2.2 for i in (0,2,4))+(1.,)
        data.materials.append(m)
sun=bpy.data.lights.new("Morning",'SUN');sun.energy=2.0;sun.angle=.085
ob=bpy.data.objects.new("Morning",sun);s.collection.objects.link(ob)
ob.rotation_euler=Vector((.55,.38,-1)).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new("Overview")
cam.type='ORTHO';cam.ortho_scale=info["extent"][2]*1.08;cam.clip_end=3200
camera=bpy.data.objects.new('CAM_Huxi_Overview',cam)
s.collection.objects.link(camera);s.camera=camera
focus=Vector((info['extent'][0],-info['extent'][1],0))
camera.location=focus+Vector((0,-887,1107))
camera.rotation_euler=(focus-camera.location).to_track_quat('-Z','Y').to_euler()
s.render.resolution_x=2048;s.render.resolution_y=1260;s.render.resolution_percentage=100
s.view_settings.view_transform='Standard'
s.view_settings.exposure=1.1
for scr in bpy.data.screens:
    for area in scr.areas:
        if area.type=='VIEW_3D':
            v=area.spaces.active
            v.clip_end=3600;v.clip_start=.12
            v.region_3d.view_distance=813
            v.region_3d.view_location=focus
            v.region_3d.view_perspective='CAMERA'
            v.shading.color_type='VERTEX'
            v.overlay.show_overlays=False
s.render.engine='BLENDER_WORKBENCH'
s.display.shading.color_type='VERTEX'
s.display.shading.light='STUDIO'
s.display.shading.show_shadows=True
s.display.shading.show_cavity=True
s.display.shading.cavity_type='WORLD'
s.display.shading.curvature_ridge_factor=.44
s.display.shading.studiolight_rotate_z=.54
s.render.image_settings.file_format='PNG'
s.render.filepath=str(root/'展示/校园鸟瞰.png')
bpy.context.preferences.filepaths.save_version=0
bpy.context.view_layer.update()
base=root/'分栋模型'
base.mkdir(exist_ok=True)
# Link just one labelled assembly into each file. Its meshes retain the correct campus coordinates.
# A dedicated camera fits the complete assembly, including roof plant, annexes and canopies.
for n,collection in sorted(districts.items()):
    title='%02d_'%n+info['groups'][str(n)]
    scene=bpy.data.scenes.new(title)
    scene.collection.children.link(collection)
    scene.world=s.world
    scene.collection.objects.link(bpy.data.objects['Morning'])
    scene.render.resolution_x=1552;scene.render.resolution_y=1024;scene.render.resolution_percentage=100
    scene.view_settings.view_transform='Standard'
    scene.render.engine='BLENDER_WORKBENCH'
    shading=scene.display.shading
    shading.color_type='VERTEX';shading.light='STUDIO';shading.show_cavity=True
    shading.cavity_type='BOTH';shading.show_shadows=True
    cloud=[]
    for piece in collection.objects:
        if piece.type=='MESH':cloud.extend([Vector(pt) for pt in piece.bound_box])
    assert cloud,title
    xyz=np.array(cloud)
    center=Vector((xyz.max(axis=0)+xyz.min(axis=0))*.5)
    first=next((row for row in info['sites'] if row[1]==n),None)
    heading=(first[5] if first else .6283)-.49
    cdata=bpy.data.cameras.new('View '+title)
    cdata.type='ORTHO'
    cdata.clip_end=2600.
    view=bpy.data.objects.new('CAM '+title,cdata)
    scene.collection.objects.link(view)
    scene.camera=view
    offset=Vector((-math.sin(heading),-math.cos(heading),.697))
    scene['orbit_center']=list(center)
    view.location=center+offset*max(67.,2.*max(xyz.max(axis=0)-xyz.min(axis=0)))
    rot=(-offset).to_track_quat('-Z','Y')
    view.rotation_euler=rot.to_euler()
    extent=np.abs(np.array([rot.inverted()@(v-center) for v in cloud])).max(axis=0)
    cdata.ortho_scale=max(extent[0],extent[1]*1.52)*2.22
    bpy.data.libraries.write(str(base/(title+'.blend')),{scene},compress=True)
    bpy.data.scenes.remove(scene)
    bpy.data.objects.remove(view,do_unlink=True)
    bpy.data.cameras.remove(cdata)
    print('Saved',title,flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'CQUST_Campus.blend'),compress=True)
bpy.ops.render.render(write_still=True)
# The campus blend above contains the entire model. Keep only the library
# hierarchy in this independent editing file, with every storey switchable.
# Show a small piece of the approach even when the library is opened alone.
site_x,site_z=info['library']['center']
yaw=info['library']['angle']
for ob in list(trees.objects):
    dx=ob.location.x-site_x
    dz=-ob.location.y-site_z
    u=dx*math.cos(yaw)+dz*math.sin(yaw)
    v=dz*math.cos(yaw)-dx*math.sin(yaw)
    if abs(abs(u)-23.45)<.02 and 21.<v<37.:
        ob.name='Library_CourtTree_'+ob.name[-4:]
        modules[8].objects.link(ob)
for col in list(s.collection.children):
    if col!=lib:s.collection.children.unlink(col)
for ob in list(s.collection.objects):
    if ob not in [camera] and ob.type!='LIGHT':s.collection.objects.unlink(ob)
# Remove unused data from the independent output, after saving the complete scene.
bpy.data.orphans_purge(do_recursive=True)
s.name='CQUST | 图书馆'
s.render.filepath=str(root/'展示/图书馆建模.png')
s.render.resolution_x=1500;s.render.resolution_y=840
s.display.shading.show_shadows=False
s.display.shading.cavity_type='BOTH'
cam.type='PERSP'
cam.lens=35.
camera.name='Library_Front'
x,z=info['library']['center']
a=info['library']['angle']
def lp(u,v,y):return Vector((x+u*math.cos(a)-v*math.sin(a),-z-u*math.sin(a)-v*math.cos(a),y))
mesh=bpy.data.meshes.new('Library_Forecourt_Base')
mesh.from_pydata([lp(u,v,-.024) for u,v in [(-27,11),(-27,53),(27,53),(27,11)]],[],[(0,1,2,3)])
mesh.update()
colors=mesh.color_attributes.new(name='Tint',type='FLOAT_COLOR',domain='POINT')
for col in colors.data:col.color=(.70,.64,.55,1.)
mesh.materials.append(paint)
modules[8].objects.link(bpy.data.objects.new('Library_Forecourt_Base',mesh))
def interior_camera(name,loc,focus):
    cd=bpy.data.cameras.new(name);cd.lens=23.;cd.clip_start=.024
    ob=bpy.data.objects.new(name,cd);s.collection.objects.link(ob)
    ob.location=lp(*loc)
    ob.rotation_euler=(lp(*focus)-ob.location).to_track_quat('-Z','Y').to_euler()
interior_camera('Library_2F_书库',(24.31,6.04,6.9),(13.,1.56,6.923))
interior_camera('Library_B1_车库',(13.,-2.9,.116),(-3.,.9,-.069))
interior_camera('Library_1F_大厅',(0.,9.57,4.15),(0.,-1.,4.12))
camera.location=lp(0,81,6.62)
camera.rotation_euler=(lp(0,11,6.27)-camera.location).to_track_quat('-Z','Y').to_euler()
for scr in bpy.data.screens:
    for area in scr.areas:
        if area.type=='VIEW_3D':
            v=area.spaces.active
            v.clip_start=.015
            v.region_3d.view_location=lp(0,0,11)
            v.region_3d.view_distance=48
            v.region_3d.view_perspective='CAMERA'
            v.shading.show_cavity=True
            v.region_3d.view_camera_zoom=13
bpy.ops.wm.save_as_mainfile(filepath=str(root/'CQUST_Library.blend'))
bpy.ops.render.render(write_still=True)
# A libraries.write scene initially borrows the startup viewport. Reopen the generated scenes and
# save camera-framed UI state so opening an individual file shows its colours and real footprint.
for n in sorted(districts):
    path=base/('%02d_'%n+info['groups'][str(n)]+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    scene=bpy.context.scene
    assert scene.camera is not None and scene.name.startswith('%02d_'%n)
    assert all(o.data.color_attributes.get("Tint") for o in scene.objects if o.type=="MESH")
    target=Vector(scene['orbit_center'])
    for scr in bpy.data.screens:
        for area in scr.areas:
            if area.type!='VIEW_3D':continue
            v=area.spaces.active
            v.camera=scene.camera
            v.clip_start=.035;v.clip_end=3200.
            v.shading.type='SOLID';v.shading.color_type='VERTEX';v.shading.show_cavity=True
            v.shading.cavity_type='BOTH';v.shading.light='STUDIO'
            v.overlay.show_overlays=False
            v.region_3d.view_camera_zoom=12
            v.region_3d.view_location=target
            v.region_3d.view_distance=scene.camera.data.ortho_scale*.82
            v.region_3d.view_perspective='CAMERA'
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    print("CHECK",scene.name,len(scene.objects),flush=True)
