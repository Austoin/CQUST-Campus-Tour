extends Node3D

# The shell, eight occupancy levels and shelf masters are separate Blender meshes.
# Only the adjacent room is visible. All slabs keep permanent physics contacts.
var game
var info
var center:Vector2
var angle0:float
var rooms=[]
var level=-1
var active=-2
var menu=false
var inside=false
var local=Vector2.ZERO

func setup(root):
    game=root
    info=game.campus_data.library
    center=Vector2(info.center[0],info.center[1])
    angle0=info.angle
    for i in info.heights.size():
        var room=Node3D.new()
        room.name="Level"+str(i)
        add_child(room)
        rooms.append(room)
    var packed=preload("res://Library.glb").instantiate()
    add_child(packed)
    var masters={}
    for ob in packed.find_children("*","MeshInstance3D",true,false):
        var key=str(ob.name)
        if key.begins_with("LibShelf_"):
            ob.hide()
            masters[key]=ob.mesh
            continue
        var mode=0
        if key.begins_with("Library_F") and key.substr(9,1).is_valid_int():
            var floor_id=int(key.substr(9,1))
            ob.reparent(rooms[floor_id])
            mode=8 if key.ends_with("_Carpet") else 7
        elif key=="Library_B1_Parking":
            mode=9
        elif key=="Library_water":mode=12
        elif key=="Library_Window":mode=10
        elif key=="Library_Plaza":mode=11
        ob.material_override=game.paint(mode)
        ob.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF if mode in [7,8,9,12] else GeometryInstance3D.SHADOW_CASTING_SETTING_DOUBLE_SIDED
    # The shelf masters are shared across the entire building, partitioned by wing.
    var runs={}
    for s in info.shelves:
        var k=Vector3i(int(s[4]),int(s[5]),int((Vector2(s[0],s[1])-center).rotated(-angle0).x>0))
        if not runs.has(k):runs[k]=[]
        runs[k].append(s)
    for k in runs:
        var mesh=MultiMesh.new()
        mesh.transform_format=MultiMesh.TRANSFORM_3D
        mesh.mesh=masters["LibShelf_"+str(k.x)]
        mesh.instance_count=runs[k].size()
        for j in runs[k].size():
            var s=runs[k][j]
            mesh.set_instance_transform(j,Transform3D(Basis(Vector3.UP,-s[3]),Vector3(s[0],s[2],s[1])))
        var ob=MultiMeshInstance3D.new()
        ob.multimesh=mesh
        ob.material_override=game.paint(7)
        ob.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
        rooms[k.y].add_child(ob)
    print("LIBRARY ",rooms.size()," levels / ",info.shelves.size()," bookcases")
    sync()

func point(x,z):
    return center+Vector2(x,z).rotated(angle0)
func label(i):
    return ("B1" if i==0 else str(i)+"F")+"   "+info.names[i]

func sync():
    var p=game.player.position
    local=(Vector2(p.x,p.z)-center).rotated(-angle0)
    var in_hall=absf(local.x)<25.96 and absf(local.y)<11.08
    var in_drive=absf(local.x-14.)<3.1 and local.y>=-21. and local.y< -10.9
    inside=in_hall or in_drive
    level=-1
    if inside:
        level=0
        for i in range(1,8):
            if p.y>=info.heights[i]-.16:level=i
    if not inside:menu=false
    var next=level if level>=0 else (1 if absf(local.x)<32. and local.y>10. and local.y<83. else -1)
    if active!=next:
        active=next
        for i in rooms.size():rooms[i].visible=i==next
    if game.petals:game.petals.visible=not inside and not game.locked_view

func arrive(idx):
    if idx<0 or idx>=rooms.size():return
    var destination=point(0.,-5.58)
    menu=false
    game.teleport(destination.x,destination.y,rad_to_deg(angle0)+180.,info.heights[idx]+.009)
    game.pitch=.089
    game.zoom=2.78
    game.camera_follow(0.,true)
    game.camera.reset_physics_interpolation()
    game.guide.notify(label(idx))

func handle(event):
    if game.locked_view or game.show_map:return false
    if event is InputEventKey and event.pressed and not event.echo:
        var k=event.keycode
        if k==KEY_F and inside:
            menu=not menu
            game.guide.show()
            game.guide.ttl=0.
            return true
        if menu:
            if k==KEY_ESCAPE:menu=false
            elif k>=KEY_0 and k<=KEY_7:arrive(k-KEY_0)
            elif k>=KEY_KP_0 and k<=KEY_KP_7:arrive(k-KEY_KP_0)
    if menu and event is InputEventMouseButton and event.pressed and event.button_index==MOUSE_BUTTON_LEFT:
        var pos=game.guide.get_local_mouse_position()
        for row in game.guide.lift_rows:
            if row[0].has_point(pos):
                arrive(row[1])
                return true
        menu=false
    return menu
