extends Node
# Every mesh remains in the campus coordinate frame. A separate camera layer lets the viewer
# show the same geometry and instanced windows without the neighbouring roofs or tree crowns.
const MASK=1<<14
var game
var index=0
var open=false
var solo=true
var azimuth=0.
var altitude=.42
var radius=70.
var center=Vector3.ZERO
var original_mask=1
var members={}
var boxes={}
var plinth
var saved_environment
var studio

func register(n,ob):
    if not members.has(n):members[n]=[]
    members[n].append(ob)
    if ob is MeshInstance3D:
        var box=ob.global_transform*ob.get_aabb()
        if boxes.has(n):box=boxes[n].merge(box)
        boxes[n]=box

func setup(root):
    game=root
    for ob in root.find_children("*","MeshInstance3D",true,false):
        var label=str(ob.name)
        if label.begins_with("B") and label.length()>=4 and label[3]=="_" and label.substr(1,2).is_valid_int():
            register(int(label.substr(1,2)),ob)
        elif label.begins_with("Track_detail_"):register(int(label.get_slice("_",2)),ob)
        elif label.begins_with("Library_"):register(1,ob)
    for ob in root.find_children("Site*","MultiMeshInstance3D",true,false):
        register(int(str(ob.name).substr(4,2)),ob)
    plinth=MeshInstance3D.new()
    var slab=PlaneMesh.new()
    slab.size=Vector2(2800.,2800.)
    plinth.mesh=slab
    var surface=ShaderMaterial.new()
    surface.shader=preload("res://studio.gdshader")
    plinth.material_override=surface
    plinth.layers=MASK
    plinth.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    plinth.hide()
    add_child(plinth)
    studio=root.camera.environment.duplicate()
    studio.background_mode=Environment.BG_COLOR
    studio.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
    studio.fog_enabled=false
    studio.ambient_light_energy=.55
    for lamp in root.find_children("*","DirectionalLight3D",true,false):
        lamp.layers|=MASK
    studio.background_color=Color("dee5e6")

func nearest():
    var pos=Vector2(game.player.position.x,game.player.position.z)
    var minimum=INF
    var hit=1
    for row in game.campus_data.places:
        var distance=minf(pos.distance_to(Vector2(row[2],row[3])),pos.distance_to(Vector2(row[4],row[5])))
        if distance<minimum:
            hit=int(row[0])
            minimum=distance
    for site in game.campus_data.sites:
        var p=(pos-Vector2(site[2][0],site[2][1])).rotated(-site[5]).abs()-Vector2(site[3],site[4])*.5
        var d=p.max(Vector2.ZERO).length()
        if d<minimum:
            hit=int(site[1])
            minimum=d
    return hit

func enter():
    if open:return
    if game.locked_view:game.aerial(false)
    game.show_map=false
    game.library.menu=false
    game.locked_view=true
    game.guide.show()
    open=true
    original_mask=game.camera.cull_mask
    saved_environment=game.camera.environment
    game.camera.near=.16
    game.camera.fov=42.
    select(nearest())

func mark(visible):
    if index==0:return
    for ob in members[index]:
        if visible:ob.layers|=MASK
        else:ob.layers&=~MASK

func select(number):
    mark(false)
    index=wrapi(int(number)-1,0,game.campus_data.places.size())+1
    mark(true)
    var box=boxes[index]
    center=box.get_center()
    var span=box.size
    var boxes2=PackedVector4Array()
    var frames=PackedVector4Array()
    for site in game.campus_data.sites:
        if int(site[1])!=index:continue
        boxes2.append(Vector4(site[2][0],site[2][1],site[3]*.5,site[4]*.5))
        frames.append(Vector4(cos(site[5]),sin(site[5]),site[6],0.))
    var paint=plinth.material_override
    paint.set_shader_parameter("span",maxf(span.x,span.z))
    paint.set_shader_parameter("focus",Vector2(center.x,center.z))
    paint.set_shader_parameter("count",boxes2.size())
    boxes2.resize(48)
    frames.resize(48)
    paint.set_shader_parameter("rects",boxes2)
    paint.set_shader_parameter("frame",frames)
    var dims=game.get_viewport().get_visible_rect().size
    var aspect=dims.x/dims.y
    azimuth=deg_to_rad(game.campus_data.places[index-1][6])-.47
    altitude=.39
    if index in [3,20,23]:altitude=.83
    if index in [2,4,6,7,8,11,13,16,24]:altitude=.61
    radius=0.
    var v=Vector3.FORWARD.rotated(Vector3.RIGHT,-altitude).rotated(Vector3.UP,-azimuth)
    var inverse=Basis.looking_at(v).inverse()
    for m in range(8):
        var p=inverse*(box.get_endpoint(m)-center)
        # Use each corner's depth, including the two nearest corners which can clip a perspective view.
        radius=maxf(radius,maxf(absf(p.x)/aspect,absf(p.y))*3.02+p.z)
    radius+=2.5
    update()

func update():
    var camera=game.camera
    camera.near=clampf(radius*.047,.045,10.)
    camera.cull_mask=MASK if solo else original_mask
    camera.environment=studio if solo else saved_environment
    plinth.position=Vector3(center.x,-.147,center.z)
    plinth.visible=solo
    game.petals.visible=false
    camera.position=center+Vector3(0.,sin(altitude),cos(altitude)).rotated(Vector3.UP,-azimuth)*radius
    camera.position.y=maxf(.24,camera.position.y)
    camera.look_at(center)
    camera.reset_physics_interpolation()
    game.guide.queue_redraw()

func leave():
    mark(false)
    index=0
    open=false
    game.locked_view=false
    game.camera.environment=saved_environment
    game.camera.cull_mask=original_mask
    game.camera.near=.045
    plinth.hide()
    game.library.sync()
    game.camera_follow(0.,true)
    game.camera.reset_physics_interpolation()

func handle(e):
    if not open:
        if e is InputEventKey and e.pressed and not e.echo and e.keycode==KEY_G:
            enter()
            return true
        return false
    if e is InputEventKey and e.pressed and not e.echo:
        match e.keycode:
            KEY_ESCAPE,KEY_G:leave()
            KEY_LEFT,KEY_PAGEUP:select(index-1)
            KEY_RIGHT,KEY_PAGEDOWN:select(index+1)
            KEY_C:select(index)
            KEY_B:
                leave()
                game.aerial(true)
            KEY_M:
                leave()
                game.show_map=true
            KEY_TAB:
                solo=not solo
                update()
            KEY_H:game.guide.visible=not game.guide.visible
            KEY_ENTER,KEY_KP_ENTER:
                var row=game.campus_data.places[index-1]
                leave()
                game.teleport(row[4],row[5],row[6])
    elif e is InputEventMouseMotion:
        if e.button_mask&MOUSE_BUTTON_MASK_LEFT:
            azimuth+=e.relative.x*.005
            altitude=clampf(altitude+e.relative.y*.005,.025,1.54)
            update()
        if e.button_mask&MOUSE_BUTTON_MASK_RIGHT:
            var scale=radius*.777/maxf(1.,game.get_viewport().get_visible_rect().size.y)
            center+=(-game.camera.basis.x*e.relative.x+game.camera.basis.y*e.relative.y)*scale
            center.y=maxf(.051,center.y)
            update()
    elif e is InputEventMouseButton and e.pressed:
        if e.button_index in [MOUSE_BUTTON_WHEEL_DOWN,MOUSE_BUTTON_WHEEL_UP]:
            radius=clampf(radius*(1.12 if e.button_index==MOUSE_BUTTON_WHEEL_DOWN else .889),2.,1080.)
            update()
    return true
