extends Node3D
const GUIDE=preload("res://guide.gd")
const MAP_PATH="res://map.json"
var campus_data:Dictionary
var viewer=preload("res://building_view.gd").new()
var library=preload("res://library.gd").new()
var yaw=0.
var pitch=.046
var distance=4.4
var zoom=4.4
var hero_height=1.03

var elapsed=0.
var bells=[]
var found=[]
var guide

var ground_mats={}
var font=SystemFont.new()
var show_map=false
var debug_mode=false
var orbit=0.
var free_view=false
var eye_view=false
var locked_view=false
var petals:MultiMeshInstance3D

var test_axis=Vector2.ZERO
var test_run=false
var ready_done=false
var fields=[]
var bridges=[]
var foot_lift=0.
@onready var player=$Player
@onready var camera=$Camera
func _ready():
    campus_data=JSON.parse_string(FileAccess.get_file_as_string(MAP_PATH))
    font.font_names=PackedStringArray(["Microsoft YaHei UI","Microsoft YaHei","DengXian","Noto Sans CJK SC","SimHei"])
    font.font_weight=600
    debug_mode=OS.get_cmdline_user_args().has("--campus-test")
    environment()
    scenery()
    add_child(library)
    library.setup(self)
    collision()
    for raw in campus_data.bridges:
        var bridge=PackedVector2Array()
        for pt in raw:bridge.append(Vector2(pt[0],pt[1]))
        bridges.append(bridge)
    for raw in campus_data.fields:
        var field=PackedVector2Array()
        for pt in raw:field.append(Vector2(pt[0],pt[1]))
        fields.append(field)
    add_child(viewer)
    viewer.setup(self)
    for i in campus_data.signs.size():
        var item=campus_data.signs[i]
        var l=letter(item)
        if campus_data.owners.has(str(i)):viewer.register(int(campus_data.owners[str(i)]),l)
        elif item.size()>9:viewer.register(1,l)
    for point in campus_data.bells:chime(point)
    petal_shower()
    var layer=CanvasLayer.new()
    add_child(layer)
    guide=GUIDE.new()
    guide.game=self
    layer.add_child(guide)
    respawn()
    ready_done=true
    if debug_mode:
        var test=preload("res://inspect.gd").new()
        add_child(test)
        test.call_deferred("start",self)

func environment():
    var env=Environment.new()
    env.background_mode=Environment.BG_SKY
    env.sky=Sky.new()
    var sky=ShaderMaterial.new()
    sky.shader=preload("res://sky.gdshader")
    env.sky.sky_material=sky
    env.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color=Color("e4ecff")
    env.ambient_light_energy=.46
    env.reflected_light_source=Environment.REFLECTION_SOURCE_DISABLED
    env.fog_enabled=true
    env.fog_mode=Environment.FOG_MODE_DEPTH
    env.fog_light_color=Color("bcd1db")
    env.fog_depth_begin=45.
    env.fog_depth_end=538.
    env.fog_depth_curve=1.28
    env.fog_density=.965
    env.fog_sky_affect=0.
    camera.environment=env
    var sun=DirectionalLight3D.new()
    add_child(sun)
    sun.position=Vector3(-.71,1.,.65)
    sun.look_at(Vector3.ZERO)
    sun.light_color=Color("fff3df")
    sun.light_energy=.51
    sun.shadow_enabled=true
    sun.directional_shadow_mode=DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS
    sun.directional_shadow_max_distance=101.
    sun.directional_shadow_split_1=.085
    sun.directional_shadow_split_2=.245
    sun.directional_shadow_split_3=.55
    sun.shadow_opacity=.76
    sun.shadow_normal_bias=1.29
    sun.shadow_bias=.095
    sun.light_specular=.12
    var fill=DirectionalLight3D.new()
    add_child(fill)
    fill.position=Vector3(.71,.28,-1)
    fill.look_at(Vector3.ZERO)
    fill.light_color=Color("dce7fe")
    fill.light_energy=.218
    fill.light_specular=0.

func paint(mode:int):
    if not mode in ground_mats:
        var mat=ShaderMaterial.new()
        mat.shader=preload("res://grounds.gdshader")
        mat.set_shader_parameter("region",mode)
        mat.set_shader_parameter("site_ao",preload("res://SiteAO.png"))
        ground_mats[mode]=mat
    return ground_mats[mode]

func scenery():
    var packed=preload("res://Campus.glb").instantiate()
    add_child(packed)
    var forest={}
    var modules={}
    for ob in packed.find_children("*","MeshInstance3D",true,false):
        var key=str(ob.name)
        if key.begins_with("Kit_"):
            ob.hide()
            modules[key]=ob.mesh
            continue
        if key.begins_with("Tree_"):
            ob.hide()
            forest[key]=ob.mesh
            continue
        var mode=0
        if key=="Hills":mode=6
        elif key=="Grass":mode=1
        elif key=="Paving":mode=2
        elif key.begins_with("B") and not ("Courts" in key or "Stadium" in key):mode=13
        elif key=="Lake" or key=="Library_water":mode=4
        elif key.begins_with("Track_detail") or key=="Courts" or key.begins_with("Stadium_") or key=="Tonghui_bridge":mode=5
        ob.material_override=paint(mode)
        if mode in [1,2,4] or key in ["Hills","Skyline"]:
            ob.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
        else:ob.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_DOUBLE_SIDED
    # The module meshes are exported once. Use one instanced draw per type and district.
    for key in campus_data.kits:
        var by_site={}
        for i in campus_data.kits[key]:
            var n=int(i[0])
            if not by_site.has(n):by_site[n]=[]
            by_site[n].append(i)
        for n in by_site:
            var items=by_site[n]
            var facade=MultiMeshInstance3D.new()
            var mm=MultiMesh.new()
            mm.transform_format=MultiMesh.TRANSFORM_3D
            mm.mesh=modules[key]
            mm.instance_count=items.size()
            for j in items.size():
                var a=items[j]
                var basis=Basis(Vector3.UP,-a[4])*Basis.from_scale(Vector3(a[5],a[6],a[7]))
                mm.set_instance_transform(j,Transform3D(basis,Vector3(a[1],a[3],a[2])))
            facade.name="Site%02d_"%n+key
            facade.multimesh=mm
            facade.material_override=paint(13)
            facade.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_DOUBLE_SIDED
            add_child(facade)
    # Separate groves let the renderer cull trees behind the camera.
    var patches={}
    for item in campus_data.trees:
        var sector=Vector3i(floori(item[0]/86.),int(item[2]),floori(item[1]/86.))
        if not patches.has(sector):patches[sector]=[]
        patches[sector].append(item)
    for sector in patches:
        var items=patches[sector]
        var grove=MultiMeshInstance3D.new()
        grove.multimesh=MultiMesh.new()
        grove.multimesh.transform_format=MultiMesh.TRANSFORM_3D
        grove.multimesh.mesh=forest["Tree_"+str(sector.y)]
        grove.multimesh.instance_count=items.size()
        for j in range(items.size()):
            var o=items[j]
            grove.multimesh.set_instance_transform(j,Transform3D(Basis(Vector3.UP,-o[4]).scaled(Vector3.ONE*o[3]),Vector3(o[0],0,o[1])))
        grove.material_override=paint(3)
        grove.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_DOUBLE_SIDED
        add_child(grove)
    print("CAMPUS ",campus_data.blocks.size()," buildings ",campus_data.trees.size()," trees ",campus_data.places.size()," areas")

func collision():
    var world=StaticBody3D.new()
    add_child(world)
    # The six rotated ground slabs leave a real opening down to B1.
    for b in campus_data.library.ground:
        var slab=CollisionShape3D.new()
        var shape=BoxShape3D.new()
        shape.size=Vector3(b[2],.40,b[3])
        slab.shape=shape
        slab.position=Vector3(b[0],-.225,b[1])
        slab.rotation.y=-campus_data.library.angle
        world.add_child(slab)
    # Shore barriers are for the character only. Let the camera look across the lake.
    var shore=StaticBody3D.new()
    shore.collision_layer=2
    add_child(shore)
    player.collision_mask=3
    var chunks={}
    for b in campus_data.colliders:
        var c=CollisionShape3D.new()
        var box=BoxShape3D.new()
        box.size=Vector3(b[2],b[5],b[3])
        c.shape=box
        c.rotation.y=-b[4]
        c.position=Vector3(b[0],b[6]+b[5]/2.,b[1])
        if int(b[7])==2:shore.add_child(c)
        else:
            var key=Vector2i(floor(b[0]/32.),floor(b[1]/32.))
            if not key in chunks:
                chunks[key]=StaticBody3D.new()
                add_child(chunks[key])
            chunks[key].add_child(c)
    for ramp in campus_data.get("ramps",[]):
        var rise=ramp[5]
        var half=Vector3(0,.095,0)
        var c=CollisionShape3D.new()
        var box=BoxShape3D.new()
        box.size=Vector3(ramp[2],.19,sqrt(ramp[3]*ramp[3]+rise*rise))
        c.shape=box
        c.basis=Basis(Vector3.UP,-ramp[4])*Basis(Vector3.RIGHT,atan2(rise,ramp[3]))
        c.position=Vector3(ramp[0],rise*.5+(ramp[6] if ramp.size()>6 else -.025),ramp[1])-c.basis*half
        world.add_child(c)
    var trunk=CylinderShape3D.new()
    trunk.radius=.19
    trunk.height=3.37
    for tree in campus_data.trees:
        var c=CollisionShape3D.new()
        c.shape=trunk
        c.position=Vector3(tree[0],1.66,tree[1])
        var key=Vector2i(floor(tree[0]/32.),floor(tree[1]/32.))
        if not key in chunks:
            chunks[key]=StaticBody3D.new()
            add_child(chunks[key])
        chunks[key].add_child(c)

func letter(item):
    var l=Label3D.new()
    l.text=item[0]
    l.font=font
    l.font_size=84
    l.outline_size=0
    l.pixel_size=item[5]/84.
    l.modulate=Color(item[6])
    l.position=Vector3(item[1],item[3],item[2])
    l.rotation.y=-item[4]
    if item.size()>8:l.rotation.x=item[8]
    l.double_sided=false
    l.visibility_range_end=130.
    if item.size()>9 and item[9]>=0:library.rooms[int(item[9])].add_child(l)
    else:add_child(l)
    return l

func chime(point):
    var root=Node3D.new()
    root.position=Vector3(point[0],1.14,point[1])
    add_child(root)
    var gold=StandardMaterial3D.new()
    gold.albedo_color=Color('ffbd59')
    gold.metallic=.23
    gold.roughness=.44
    gold.emission_enabled=true
    gold.emission=Color('d78b27')
    var scarlet=gold.duplicate()
    scarlet.albedo_color=Color('f3425f')
    scarlet.emission=Color('ab1936')
    for i in range(5):
        var obj=MeshInstance3D.new()
        var m=CylinderMesh.new()
        m.top_radius=[.025,.152,.094,.012,.047][i]
        m.bottom_radius=[.157,.182,.104,.012,.064][i]
        m.height=[.172,.065,.045,.21,.22][i]
        obj.mesh=m
        obj.position.y=[.15,.041,.002,-.110,-.305][i]
        obj.material_override=scarlet if i in [1,4] else gold
        root.add_child(obj)
    var halo=MeshInstance3D.new()
    var ring=TorusMesh.new()
    ring.outer_radius=.39
    ring.inner_radius=.36
    halo.mesh=ring
    halo.position.y=-1.
    halo.material_override=gold
    root.add_child(halo)
    bells.append(root)
    found.append(false)

func petal_shower():
    petals=MultiMeshInstance3D.new()
    petals.physics_interpolation_mode=Node.PHYSICS_INTERPOLATION_MODE_OFF
    petals.multimesh=MultiMesh.new()
    petals.multimesh.transform_format=MultiMesh.TRANSFORM_3D
    var m=QuadMesh.new()
    m.size=Vector2(.064,.084)
    petals.multimesh.mesh=m
    petals.multimesh.instance_count=82
    petals.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    var mat=ShaderMaterial.new()
    mat.shader=preload("res://petal.gdshader")
    petals.material_override=mat
    add_child(petals)

func respawn():
    var gate=campus_data.gates[0]
    teleport(gate[1],gate[2],gate[3])
    pitch=-.028
    camera_follow(0.,true)
    camera.reset_physics_interpolation()
    if not false in found:
        found.fill(false)
        guide.ttl=0.
        for b in bells:b.show()

func teleport(x,z,deg,height=-.022):
    library.menu=false
    orbit=0.
    free_view=false
    yaw=-deg_to_rad(deg)
    pitch=-.084 if (Vector2(x,z)-library.point(0.,44.)).length()<.4 else .046
    distance=4.19
    zoom=distance
    player.reset_at(Vector3(x,height,z),PI+yaw)
    library.sync()
    if guide:guide.ttl=0.

    camera_follow(0.,true)
    camera.reset_physics_interpolation()
    show_map=false
    guide.visible=true
    guide.queue_redraw()

func aerial(enabled):
    if locked_view==enabled:return
    locked_view=enabled
    show_map=false
    guide.show()
    guide.queue_redraw()
    camera.environment.fog_enabled=not enabled
    if enabled:player.model.show()
    for mat in ground_mats.values():mat.set_shader_parameter("aerial",enabled)
    for node in ["Hills","Skyline"]:
        for ob in find_children(node,"MeshInstance3D",true,false):ob.visible=not enabled
    petals.visible=not enabled
    if enabled:
        camera.projection=Camera3D.PROJECTION_ORTHOGONAL
        var screen=get_viewport().get_visible_rect().size
        var ext=campus_data.extent
        var center=Vector3(ext[0],0.,ext[1])
        camera.size=maxf(ext[3]*.81+61.,(ext[2]+75.)*screen.y/screen.x)
        camera.position=center+Vector3(0,1150,916)
        camera.look_at(center)
        camera.near=280.
        camera.far=3100.
    else:
        camera.projection=Camera3D.PROJECTION_PERSPECTIVE
        camera.near=.045
        camera.far=1750.
        camera_follow(0.,true)
    camera.reset_physics_interpolation()

func _unhandled_input(e):
    if library.handle(e):return
    if viewer.handle(e):return
    if e is InputEventKey and e.pressed and not e.echo and e.keycode==KEY_B:
        aerial(not locked_view)
        return
    if locked_view:
        if e is InputEventKey and e.pressed and not e.echo and e.keycode in [KEY_ESCAPE,KEY_M,KEY_TAB]:
            aerial(false)
            show_map=e.keycode!=KEY_ESCAPE
        return
    if e is InputEventKey and e.pressed and not e.echo:
        match e.keycode:
            KEY_ESCAPE:
                if show_map:show_map=false
                else:get_tree().quit()
            KEY_M,KEY_TAB:
                show_map=not show_map
                guide.show()
            KEY_R:respawn()
            KEY_V:
                if not show_map:
                    eye_view=not eye_view
                    orbit=0.
                    pitch=clampf(pitch,-.096,.65)
                    camera_follow(0.,true)
                    camera.reset_physics_interpolation()
            KEY_C:
                eye_view=false
                orbit=0.
                yaw=player.model.rotation.y-PI
                pitch=.12
                zoom=4.4
            KEY_E:
                if not show_map:player.greet()
            KEY_SPACE:
                if not show_map:player.jump()
            KEY_H:
                if not show_map:guide.visible=not guide.visible
            KEY_F11:
                get_window().mode=Window.MODE_WINDOWED if get_window().mode==Window.MODE_FULLSCREEN else Window.MODE_FULLSCREEN
    if show_map:
        if e is InputEventMouseButton and e.pressed:
            if e.button_index==MOUSE_BUTTON_LEFT:guide.choose(guide.get_local_mouse_position())
            if e.button_index in [MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN]:
                guide.page=wrapi(guide.page+(1 if e.button_index==MOUSE_BUTTON_WHEEL_DOWN else -1),0,3)
        if e is InputEventKey and e.pressed and e.keycode in [KEY_PAGEDOWN,KEY_PAGEUP,KEY_LEFT,KEY_RIGHT]:
            guide.page=wrapi(guide.page+(1 if e.keycode in [KEY_RIGHT,KEY_PAGEDOWN] else -1),0,3)
        return
    if e is InputEventMouseMotion and e.button_mask&(MOUSE_BUTTON_MASK_LEFT | MOUSE_BUTTON_MASK_RIGHT):
        if e.button_mask&MOUSE_BUTTON_MASK_RIGHT:
            free_view=true
            orbit=wrapf(orbit-e.relative.x*.0052,-PI,PI)
        else:
            yaw-=e.relative.x*.0052
        pitch=clampf(pitch+e.relative.y*.0045,-1.22 if eye_view else -.096,1.19)
    if e is InputEventMouseButton and e.button_index==MOUSE_BUTTON_RIGHT and not e.pressed:free_view=false
    if e is InputEventMouseButton and e.pressed:
        if e.button_index==MOUSE_BUTTON_WHEEL_UP:zoom=maxf(1.62,zoom*.90)
        if e.button_index==MOUSE_BUTTON_WHEEL_DOWN:zoom=minf(9.6,zoom*1.11)

func camera_follow(dt,snap=false):
    # Open the field of view on the forecourt and ease back to the follow
    # camera before the stairs. Leave the first-person view user-controlled.
    var forecourt=smoothstep(22.,42.,library.local.y)*(1.-smoothstep(48.,64.,library.local.y))
    forecourt*=1.-smoothstep(4.,13.,absf(library.local.x))
    forecourt*=smoothstep(.78,.966,cos(yaw+orbit+library.angle0))
    var aim_height=1.423 if eye_view else (1.24 if library.inside else 1.03+.63*forecourt)
    hero_height=aim_height if snap else lerpf(hero_height,aim_height,1.-exp(-7.*dt))
    var anchor=player.position+Vector3.UP*hero_height
    var cam_yaw=yaw+orbit
    var dir=Vector3(sin(cam_yaw)*cos(pitch),sin(pitch),cos(cam_yaw)*cos(pitch))
    var ray=PhysicsRayQueryParameters3D.create(anchor,anchor+dir*(zoom+.19),1,[player.get_rid()])
    var hit=get_world_3d().direct_space_state.intersect_ray(ray)
    var limit=zoom if hit.is_empty() else maxf(.38,anchor.distance_to(hit.position)-.18)
    distance=limit if snap else minf(limit,lerpf(distance,limit,1.-exp(-10.*dt)))
    var target_fov=64. if eye_view else (51. if library.inside else 42.+17.5*forecourt)
    camera.fov=target_fov if snap else lerpf(camera.fov,target_fov,1.-exp(-8.*dt))
    camera.position=anchor+dir*(.004 if eye_view else distance)
    camera.look_at(camera.position-dir,Vector3.UP)
    player.model.visible=not eye_view and distance>.54
    for m in [1,2,3,5,8,9,11]:
        if m in ground_mats:ground_mats[m].set_shader_parameter("feet",Vector2(player.position.x,player.position.z))

func _physics_process(dt):
    if not ready_done:return
    if not debug_mode and not Input.is_mouse_button_pressed(MOUSE_BUTTON_RIGHT):free_view=false
    if not free_view:orbit=lerpf(orbit,0.,1.-exp(-8.*dt))
    var stick=Input.get_vector("ui_left","ui_right","ui_up","ui_down")
    stick+=Vector2(int(Input.is_physical_key_pressed(KEY_D))-int(Input.is_physical_key_pressed(KEY_A)),int(Input.is_physical_key_pressed(KEY_S))-int(Input.is_physical_key_pressed(KEY_W)))
    var fast=Input.is_key_pressed(KEY_SHIFT)
    if debug_mode:
        stick=test_axis
        fast=test_run
    if show_map or locked_view or library.menu:stick=Vector2.ZERO
    player.yaw=yaw
    player.step(dt,stick,fast)
    library.sync()
    # Surface decals are above the collision plane by a few millimetres.
    var at=Vector2(player.position.x,player.position.z)
    var lift=.004
    for field in fields:
        if Geometry2D.is_point_in_polygon(at,field):
            lift=.017
            break
    for bridge in bridges:
        if Geometry2D.is_point_in_polygon(at,bridge):
            lift=.014
            break
    foot_lift=move_toward(foot_lift,lift,dt*.16)
    player.model.position.y=foot_lift
    if not locked_view:camera_follow(dt)
    for i in range(bells.size()):
        var b=bells[i]
        if found[i]:continue
        b.rotation.y=elapsed*1.8
        b.rotation.z=sin(i+elapsed*2.4)*.105
        b.position.y=1.18+.119*sin(elapsed*2.+i)
        if player.position.distance_to(b.position)<1.94 and not locked_view:
            found[i]=true
            b.hide()
            guide.notify("五枚风铃已集齐    ·    R  再来一次" if not false in found else "拾得风铃   %d / 5"%found.count(true))

func _process(dt):
    elapsed+=dt
    for i in range(petals.multimesh.instance_count):
        var t=elapsed*.82+i*14.42
        var p=Vector3(fposmod(i*26.769+t*.49-player.position.x,16.)-8.,fposmod(i*3.382-t*.73,6.8),fposmod(i*33.425+.63*sin(t)-player.position.z,16.)-8.)
        petals.multimesh.set_instance_transform(i,Transform3D(Basis.from_euler(Vector3(.92*t,t*.81,1.91*t)),p))
    petals.position=player.position*Vector3(1,0,1)
    guide.queue_redraw()
