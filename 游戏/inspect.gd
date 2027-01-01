extends Node
# Opt-in local regression path, also available in the release with -- --campus-test.
var g
var out:String
var log_file:FileAccess
var failed=false
func logline(txt):
    print(txt)
    log_file.store_line(str(txt))
    log_file.flush()
func expect(value,txt):
    if not value:failed=true
    logline(("PASS " if value else "FAIL ")+txt)
func wait_ticks(n):
    for i in range(n):await get_tree().physics_frame
func snap(key):
    if DisplayServer.get_name()=="headless":return
    await RenderingServer.frame_post_draw
    var img=get_viewport().get_texture().get_image()
    var err=img.save_png(out+"/"+key+".png")
    if err!=OK:failed=true
func start(game):
    g=game
    out=OS.get_environment("CAMPUS_TEST_DIR")
    if out.is_empty():out=OS.get_user_data_dir()+"/checks"
    DirAccess.make_dir_recursive_absolute(out)
    log_file=FileAccess.open(out+"/report.txt",FileAccess.WRITE)
    if OS.get_cmdline_user_args().has("--wings"):
        await wings()
        get_tree().quit(1 if failed else 0)
        return
    if OS.get_cmdline_user_args().has("--districts") or OS.get_cmdline_user_args().has("--tour"):
        await districts()
        get_tree().quit(1 if failed else 0)
        return
    if OS.get_cmdline_user_args().has("--library"):
        await lookbook()
        get_tree().quit(1 if failed else 0)
        return
    if OS.get_cmdline_user_args().has("--fitting"):
        await fitting()
        get_tree().quit()
        return
    if OS.get_cmdline_user_args().has("--poses"):
        await sheet()
        get_tree().quit()
        return
    if OS.get_cmdline_user_args().has("--visit"):
        await visit()
        get_tree().quit(1 if failed else 0)
        return
    if OS.get_cmdline_user_args().has("--reel"):
        await reel()
        get_tree().quit(1 if failed else 0)
        return
    var p=g.player
    logline("CQUST · "+str(Engine.get_version_info().string)+" · "+DisplayServer.get_name())
    await wait_ticks(10)
    expect(p.grounded and p.clip=="Idle" and p.bones.get_bone_count()==53,"Spawn grounded / Idle / 53 bones")
    await snap("南门")
    var pos=p.position
    g.test_axis=Vector2.UP
    await wait_ticks(77)
    expect(p.clip=="Walk" and absf(p.last_speed-1.30)<.02,"Walk   "+str(p.last_speed))
    await snap("步行")
    g.test_run=true
    await wait_ticks(105)
    expect(p.clip=="Run" and absf(p.last_speed-5.0)<.02,"Run   "+str(p.last_speed))
    await snap("跑步")
    g.test_axis=Vector2.ZERO
    await wait_ticks(25)
    expect(p.clip=="Idle" and pos.distance_to(p.position)>6.,"Stop and travel")
    p.jump()
    await wait_ticks(17)
    expect(p.clip=="Jump" and p.position.y>.52,"Jump")
    await snap("跳跃")
    await wait_ticks(16)
    expect(p.clip=="Fall","Fall")
    await wait_ticks(13)
    expect(p.clip=="Land","Land")
    await wait_ticks(31)
    p.greet()
    await wait_ticks(43)
    expect(p.clip=="Wave","Wave")
    g.yaw+=PI
    g.pitch=.08
    g.distance=3.45
    g.zoom=3.45
    await wait_ticks(3)
    await snap("挥手")
    await wait_ticks(107)
    expect(p.clip=="Idle","Wave to idle")
    g.show_map=true
    await wait_ticks(4)
    await snap("地图")
    if DisplayServer.get_name()!="headless":
        g.guide.choose(g.guide.project([g.campus_data.places[1][2],g.campus_data.places[1][3]]))
        await wait_ticks(6)
        expect(not g.show_map and absf(p.position.x-g.campus_data.places[1][4])<.11,"Select 02 on map")
        for idx in [1,2]:
            g.show_map=true
            await wait_ticks(2)
            g.guide.choose(g.guide.pages[idx][0].get_center())
            await wait_ticks(2)
            await snap("导览页"+str(idx+1))
            g.guide.choose(g.guide.rows[2][0].get_center())
            await wait_ticks(5)
            expect(not g.show_map and absf(p.position.x-g.campus_data.places[11*idx+2][4])<.11,"Select district on page "+str(idx+1))
    g.show_map=false
    g.aerial(true)
    await wait_ticks(4)
    await snap("全校鸟瞰")
    g.aerial(false)
    for row in g.campus_data.places:
        g.teleport(row[4],row[5],row[6])
        await wait_ticks(6)
        expect(p.grounded and Vector2(p.position.x-row[4],p.position.z-row[5]).length()<.09,"Stop %02d "%int(row[0])+row[1])
        if int(row[0]) in [1,2,3,13,20]:await snap("区域%02d"%int(row[0]))
    for row in g.campus_data.gates:
        g.teleport(row[1],row[2],row[3])
        await wait_ticks(7)
        expect(p.grounded and Vector2(p.position.x-row[1],p.position.z-row[2]).length()<.10,"Gate "+row[0])
    var island=g.campus_data.landmarks["湖心岛"]
    var bridge=g.campus_data.landmarks["通惠桥"]
    g.teleport(island[0],island[1],0)
    await wait_ticks(7)
    expect(p.grounded,"Island")
    await snap("湖心岛")
    for i in range(5):
        var b=g.campus_data.bells[i]
        g.teleport(b[0],b[1],0.)
        await wait_ticks(5)
    expect(g.found.count(true)==5,"Five chimes collected")
    g.respawn()
    await wait_ticks(10)
    expect(g.found.count(true)==0 and p.grounded,"Replay")
    g.teleport(bridge[0],bridge[1],0.)
    g.yaw=PI*.5
    await wait_ticks(5)
    expect(p.grounded,"Bridge")
    await snap("通惠桥")
    field(0.)
    g.test_axis=Vector2.UP
    g.test_run=true
    await wait_ticks(65)
    g.test_axis=Vector2.DOWN
    await wait_ticks(34)
    expect(p.clip=="Run" and cos(p.model.rotation.y-g.yaw)>.97,"Reverse turn")
    g.test_axis=Vector2.ZERO
    await wait_ticks(28)
    expect(p.clip=="Idle" and p.last_speed<.05,"Brake")
    await walkthrough()
    g.respawn()
    var south=p.position
    await wait_ticks(7)
    g.test_axis=Vector2.UP
    g.test_run=true
    await wait_ticks(425)
    expect(p.position.distance_to(south)>32. and p.grounded,"Run through south entrance")
    logline("South axis "+str(p.position)+" distance "+str(p.position.distance_to(south)))
    g.test_axis=Vector2.ZERO
    await wait_ticks(33)
    g.test_axis=Vector2.UP
    g.test_run=false
    await wait_ticks(24)
    logline("Walking "+p.clip+" "+str(p.motion_mix)+" speed "+str(p.last_speed))
    expect(p.clip=="Walk" and p.motion_mix>.99 and absf(p.last_speed-1.30)<.01,"Resume walking")
    var observed=false
    var largest=0.
    for j in 19:
        g.test_run=true
        var old_phase=p.phase
        await wait_ticks(1)
        largest=maxf(largest,absf(wrapf(p.phase-old_phase,-.5,.5)))
        if p.sprint_mix>.03 and p.sprint_mix<.98:observed=true
    expect(observed and largest<.036 and p.sprint_mix>.98,"Continuous gait phase during acceleration")
    g.test_run=false
    await wait_ticks(18)
    expect(p.clip=="Walk" and p.sprint_mix<.02,"Run to walk without reset")
    g.test_axis=Vector2.ZERO
    g.teleport(bridge[0],bridge[1],0.)
    g.yaw=PI
    await wait_ticks(3)
    await snap("湖畔")
    g.test_run=true
    g.test_axis=Vector2.UP
    await wait_ticks(55)
    expect(p.position.z>bridge[1]+2. and p.grounded,"Bridge traversal")
    g.test_axis=Vector2.ZERO
    logline("CAMPUS TEST FAILED" if failed else "CAMPUS TEST PASSED")
    log_file.close()
    get_tree().quit(1 if failed else 0)

func field(offset):
    var row=g.campus_data.places[2]
    g.teleport(row[4]+offset,row[5],-90.)
func reel():
    g.guide.hide()
    var p=g.player
    var traces=FileAccess.open(out+"/trace.csv",FileAccess.WRITE)
    traces.store_line("frame,clip,t,px,pz,speed,l_x,l_y,l_z,r_x,r_y,r_z")
    var sk=p.bones
    var li=sk.find_bone("Ankle_L")
    if li<0:li=sk.find_bone("Ankle.L")
    var ri=sk.find_bone("Ankle_R")
    if ri<0:ri=sk.find_bone("Ankle.R")
    logline("ankles %s %s"%[li,ri])
    # Real gameplay captures: same controller, animation and camera ray as normal play.
    for f in range(780):
        if f==0:
            g.respawn()
            g.guide.hide()
            g.test_axis=Vector2.ZERO
        if f==27:g.test_axis=Vector2.UP
        if f==92:
            field(-10.)
            g.guide.hide()
            g.pitch=.083
            g.distance=3.58
            g.zoom=3.58
            g.free_view=true
            g.orbit=-PI*.5
        if f==252:g.test_run=true
        if f==404:p.jump()
        if f==485:g.test_axis=Vector2.ZERO
        if f==506:
            var bridge=g.campus_data.landmarks["通惠桥"]
            g.teleport(bridge[0],bridge[1],-178)
            g.guide.hide()
            g.free_view=true
            g.orbit=2.65
            g.distance=3.83
            g.zoom=3.83
            g.pitch=.10
            g.test_axis=Vector2.UP
            g.test_run=true
        if f>=506 and f<645:g.orbit+=.0035
        if f==645:g.test_axis=Vector2.ZERO
        if f==673:p.greet()
        await get_tree().physics_frame
        await RenderingServer.frame_post_draw
        var img=get_viewport().get_texture().get_image()
        if f==485:expect(p.grounded and absf(p.position.y)<.04 and absf(p.position.z-g.campus_data.places[2][5])<.012,"Track jump and landing")
        if f==700:expect(p.clip=="Wave","Wave after braking")
        if f%60==0:logline(str(f," ",p.clip," ",p.position," ",p.last_speed))
        if li>=0 and ri>=0:
            var a=sk.global_transform*sk.get_bone_global_pose(li).origin
            var b=sk.global_transform*sk.get_bone_global_pose(ri).origin
            traces.store_csv_line([str(f),p.clip,str(p.anim.current_animation_position),str(p.position.x),str(p.position.z),str(p.last_speed),str(a.x),str(a.y),str(a.z),str(b.x),str(b.y),str(b.z)])
        img.save_jpg(out+"/%04d.jpg"%f,.97)
    traces.close()
    log_file.close()
func sheet():
    var p=g.player
    field(-12.)
    g.guide.hide()
    g.free_view=true
    g.orbit=-PI*.50
    g.pitch=.055
    g.distance=4.16
    g.zoom=4.16
    await wait_ticks(5)
    g.test_axis=Vector2.UP
    for f in range(233):
        if f==88:g.test_run=true
        if f==149:g.orbit=PI-.36
        if f==192:g.orbit=.30
        await get_tree().physics_frame
        if (f>=21 and f<81 and (f-21)%5==0) or (f>=111 and f<147 and f%3==0) or (f>=150 and f%6==0):
            await snap("p%03d"%f)
    g.test_axis=Vector2.ZERO
    g.test_run=false
    g.orbit=PI
    g.distance=1.6
    g.zoom=1.6
    g.pitch=-.02
    await wait_ticks(48)
    await snap("portrait")
    g.orbit=.42
    await wait_ticks(8)
    await snap("back")
func fitting():
    var p=g.player
    g.guide.hide()
    g.set_physics_process(false)
    g.set_process(false)
    for ch in g.get_children():
        if ch is Node3D and ch!=p and ch!=g.camera and not ch is Light3D:ch.hide()
    var env=g.camera.environment
    env.fog_enabled=false
    env.background_mode=Environment.BG_COLOR
    env.background_color=Color("303034")
    p.position=Vector3.ZERO
    p.model.rotation.y=0
    p.bones.reset_bone_poses()
    p.anim.pause()
    for i in p.bones.get_bone_count():
        var n=p.bones.get_bone_name(i)
        if n in ["Arm_L","Arm_R","Arm.L","Arm.R"]:
            var sk=p.bones
            var b=sk.get_bone_global_pose(i)
            b.basis=Basis(Vector3.BACK,.633 if n.ends_with("L") else -.633)*b.basis
            sk.set_bone_global_pose(i,b)
    g.camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    g.camera.size=1.77
    var center=Vector3(0,.823,0)
    for flip in [["front",Vector3(0,.05,4)],["side",Vector3(-4,0,0)],["rear",Vector3(0,0,-4)],["upper",Vector3(0,2.1,3)],["three",Vector3(-2.6,.12,3.6)]]:
        g.camera.position=center+flip[1]
        g.camera.look_at(center)
        g.camera.reset_physics_interpolation()
        await wait_ticks(4)
        await snap(flip[0])
    g.camera.size=1.875
    center=Vector3(0,1.277,0)
    g.camera.position=center+Vector3(3.6,0,.025)
    g.camera.look_at(center)
    g.camera.reset_physics_interpolation()
    await wait_ticks(4)
    await snap("profile")
    g.camera.size=.63
    center=Vector3(0,1.332,0)
    g.camera.position=center+Vector3(.14,0,3)
    g.camera.look_at(center)
    g.camera.reset_physics_interpolation()
    await wait_ticks(4)
    await snap("close")
    p.face.set_blend_shape_value(p.face.find_blend_shape_by_name("Blink"),1.)
    p.face.set_blend_shape_value(p.face.find_blend_shape_by_name("Smile"),1.)
    await wait_ticks(3)
    await snap("expression")

func place(x,z,h,rot=0.):
    var l=g.library
    var dest=l.point(x,z)
    g.teleport(dest.x,dest.y,rad_to_deg(l.angle0)+rot,h+.008)
func key(k):
    var e=InputEventKey.new()
    e.pressed=true
    e.keycode=k
    g._unhandled_input(e)
func walkthrough():
    var p=g.player
    var l=g.library
    g.test_axis=Vector2.ZERO
    g.test_run=true
    place(0.,26.26,-.025)
    await wait_ticks(5)
    g.test_axis=Vector2.UP
    await wait_ticks(121)
    logline("Approach "+str(l.local)+" y "+str(p.position.y))
    expect(p.grounded and p.position.y>.61 and p.position.y<2.19,"Library staircase ascent")
    await wait_ticks(171)
    logline("Entry "+str(l.local)+" y "+str(p.position.y))
    expect(l.level==1 and l.local.y<6 and p.grounded and absf(p.position.y-2.55)<.04,"Walk through the main entrance")
    await snap("图书馆大厅")
    await wait_ticks(172)
    logline("Lifts "+str(l.local)+" gait "+str(p.clip))
    expect(p.clip=="Idle" and p.last_speed<.06 and l.local.y< -7.6 and l.local.y> -8.1,"Wall contact stops the gait")
    g.test_axis=Vector2.ZERO
    await wait_ticks(19)
    for j in [2,3,4,5,6,7,0,1]:
        key(KEY_F)
        expect(l.menu,"Open floor picker from "+str(l.level))
        if j==2:
            await wait_ticks(4)
            await snap("楼层导览")
        key(KEY_0+j)
        await wait_ticks(10)
        expect(l.level==j and p.grounded and not l.menu and absf(p.position.y-l.info.heights[j])<.04,"Take lift to "+l.label(j))
        if j==0:await snap("地下车库")
        if j==7:await snap("七楼")
    g.test_axis=Vector2.UP
    await wait_ticks(365)
    logline("Exit "+str(l.local)+" y "+str(p.position.y))
    expect(p.grounded and absf(p.position.y)<.05 and l.local.y>21.8 and not l.inside,"Walk out and descend staircase")
    g.test_axis=Vector2.ZERO
    place(14.,-23.,-.025,180.)
    await wait_ticks(6)
    await snap("车库入口")
    g.test_axis=Vector2.UP
    await wait_ticks(128)
    expect(p.grounded and p.position.y<-.82 and p.position.y> -1.42,"Descend B1 vehicle ramp")
    await wait_ticks(137)
    logline("Driveway "+str(l.local)+" y "+str(p.position.y))
    expect(l.level==0 and p.grounded and absf(p.position.y+1.5)<.04 and l.local.y> -5.,"Walk under B1 portal")
    g.test_axis=Vector2.DOWN
    await wait_ticks(331)
    logline("Back to grade "+str(l.local)+" y "+str(p.position.y))
    expect(l.local.y< -21. and p.grounded and absf(p.position.y)<.04 and not l.inside,"Walk out of B1 to rear path")
    g.test_axis=Vector2.ZERO
    place(9.4,5.99,l.info.heights[2])
    await wait_ticks(6)
    g.test_axis=Vector2.UP
    await wait_ticks(95)
    key(KEY_V)
    await wait_ticks(3)
    expect(g.eye_view and not p.model.visible,"Eye-level camera")
    await snap("书架间")
    key(KEY_V)
    await wait_ticks(2)
    expect(not g.eye_view and p.model.visible,"Third person camera")
    logline("Stacks "+str(l.local))
    expect(p.grounded and l.level==2 and l.local.y<.1 and l.local.y> -6.,"Walk between adjacent bookcases")
    await wait_ticks(26)
    g.test_axis=Vector2.RIGHT
    await wait_ticks(54)
    logline("Stop at shelf "+str(l.local)+" speed "+str(p.last_speed))
    expect(l.level==2 and l.local.x<10.1 and p.last_speed<.15,"Bookcase collision")
    g.test_axis=Vector2.ZERO
    for j in range(2,8):
        place(14.,10.18,l.info.heights[j])
        await wait_ticks(6)
        expect(l.level==j and p.grounded and absf(p.position.y-l.info.heights[j])<.04,"Front window floor "+str(j))
    g.test_axis=Vector2.ZERO
    g.respawn()
func shot(label,start,end,fov):
    var pos=g.library.point(start.x,start.z)
    var aim=g.library.point(end.x,end.z)
    g.camera.position=Vector3(pos.x,start.y,pos.y)
    g.camera.look_at(Vector3(aim.x,end.y,aim.y))
    for mat in g.ground_mats.values():mat.set_shader_parameter("feet",Vector2(2000.,2000.))
    g.camera.fov=fov
    g.camera.reset_physics_interpolation()
    await wait_ticks(5)
    await snap(label)
func lookbook():
    var l=g.library
    await wait_ticks(5)
    place(0.,35.,-.025)
    await wait_ticks(6)
    g.guide.hide()
    g.set_physics_process(false)
    g.player.hide()
    for mat in g.ground_mats.values():mat.set_shader_parameter("feet",Vector2(2000.,2000.))
    g.petals.hide()
    var env=g.camera.environment
    env.fog_depth_begin=72.
    env.fog_depth_end=482.
    await shot("图书馆正面",Vector3(0.,5.,62.),Vector3(0.,5.1,11.),50.)
    await shot("广场",Vector3(21.,7.6,51.),Vector3(-3.,7.96,11.),58.)
    await shot("正门",Vector3(0.,2.01,29.),Vector3(0.,5.37,10.),63.)
    place(10.,6.,l.info.heights[2])
    g.guide.hide()
    g.petals.hide()
    var y=l.info.heights[2]
    await shot("书架",Vector3(24.31,y+1.27,6.04),Vector3(13.,y+1.293,1.56),50.)
    await shot("书库",Vector3(23.5,y+1.31,6.02),Vector3(12.,y+1.32,.46),57.)
    await shot("阅览室",Vector3(3.76,y+1.61,9.92),Vector3(14.,y+1.16,5.),62.)
    await shot("书架通道",Vector3(9.4,y+1.4,6.65),Vector3(9.4,y+1.224,.22),61.)
    place(0.,6.,l.info.heights[1])
    g.guide.hide()
    await shot("借阅大厅",Vector3(0.,4.15,9.57),Vector3(0.,4.12,-1.),73.)
    place(0.,-5.,l.info.heights[0])
    g.guide.hide()
    await shot("地下车库",Vector3(13.,.116,-2.9),Vector3(-3.,-.069,.9),62.)
    await shot("车库坡道",Vector3(13.,1.72,-23.),Vector3(14.,.11,-10.),56.)
    await shot("电梯间",Vector3(2.54,.008,-1.22),Vector3(0.,-.08,-8.),61.)
    place(0.,1.,l.info.heights[6])
    g.guide.hide()
    await shot("电子阅览",Vector3(3.,l.info.heights[6]+1.45,6.2),Vector3(8.,l.info.heights[6]+1.28,1.3),58.)
    log_file.close()
func visit():
    var lib=g.library
    g.test_run=true
    place(0.,44.,-.025)
    g.guide.hide()
    await wait_ticks(6)
    for i in range(1212):
        if i==16:g.test_axis=Vector2.UP
        if i>180 and i<364:g.pitch=lerpf(-.084,.011,(i-180.)/184.)
        if i==491:g.test_axis=Vector2.ZERO
        if i==516:
            expect(lib.level==1 and g.player.grounded,"Entry during recorded run")
            key(KEY_F)
        if i==593:
            key(KEY_2)
            g.guide.hide()
            g.test_run=false
            g.test_axis=Vector2.UP
        if i==663:
            key(KEY_V)
            place(23.7,6.14,lib.info.heights[2],-90.)
            g.test_axis=Vector2.UP
            g.pitch=.002
            g.guide.hide()
        if i>=663 and i<846:
            g.free_view=true
            g.orbit=-.32-.29*smoothstep(663.,846.,i)
        if i==846:
            g.free_view=false
            key(KEY_V)
            place(9.4,6.31,lib.info.heights[2])
            g.guide.hide()
            g.test_run=true
            g.pitch=.076
            g.zoom=2.83
        if i==974:
            expect(lib.level==2 and g.player.grounded and lib.local.y< -2.,"Cross stacks during recorded run")
            place(14.,-18.1,-.447,180.)
            g.pitch=.02
            g.guide.hide()
        if i==1178:
            g.test_axis=Vector2.ZERO
            expect(lib.level==0 and g.player.grounded,"Garage during recorded run")
        await get_tree().physics_frame
        await RenderingServer.frame_post_draw
        if i%2==0:
            var img=get_viewport().get_texture().get_image()
            if img.save_jpg(out+"/%04d.jpg"%(i/2),.973)!=OK:failed=true
    log_file.close()
func districts():
    var video=OS.get_cmdline_user_args().has("--tour")
    g.guide.hide()
    g.set_physics_process(false)
    g.set_process(false)
    g.player.hide()
    g.petals.hide()
    var env=g.camera.environment
    env.fog_depth_begin=88.
    env.fog_depth_end=545.
    var frames=0
    var focus_by_name={}
    for b in g.campus_data.sites:focus_by_name[b[0]]=b
    var shots=[
        ["02_C",55.,59.,95.,9.],["04_Lecture",68.,49.,67.,10.],
        ["05_South",-55.,51.,86.,8.],["06_Lobby",-23.,40.,59.,9.],["07_A",40.,47.,108.,9.],
        ["08_South",53.,52.,84.,8.],["09_Assembly",36.,25.,58.,4.],["10_Tower",58.,29.,99.,24.],
        ["11_South",-68.,67.,99.,8.],["12_Administration",34.,39.,62.,9.],["13_He_07",29.,61.,86.,6.],
        ["14_Lakeside",36.,31.,-61.,7.],["15_Entry",-31.,39.,66.,8.],["16_Tower_03",78.,78.,99.,17.],
        ["17_Graduate",-16.,26.,97.,22.],["18_Tennis",43.,32.,55.,4.],["19_Arena",53.,23.,86.,12.],
        ["21_Clinic",4.,10.,22.,6.],["22_Gallery",-60.,17.,42.,8.],["24_Rong_06",22.,18.,83.,10.],
        ["25_Theatre",26.,28.,32.,5.],["26_Training",34.,42.,74.,5.],["27_Hydrate",3.,8.,24.,5.],
        ["28_Innovation",-38.,37.,112.,22.],["29_Service",28.,21.,53.,5.],["30_Control",-30.,21.,49.,4.],
        ["31_Maker",23.,16.,35.,5.],["32_Structure",24.,35.,32.,4.],["33_Wind",24.,28.,50.,5.],
        ["10_Tower",-21.,19.,38.,22.],["11_South",19.,12.,35.,9.],["19_Arena",20.,8.,50.,11.],
        ["24_Rong_06",21.,10.,32.,10.],["19_Arena",-9.,2.3,13.,3.],["02_C",1.2,1.54,5.65,1.2]]
    var preview=OS.get_cmdline_user_args().has("--endpoints")
    var caption=Label.new()
    if video:
        var overlay=CanvasLayer.new()
        add_child(overlay)
        overlay.add_child(caption)
        var box=StyleBoxFlat.new()
        box.bg_color=Color("152d39df")
        box.set_corner_radius_all(9)
        box.content_margin_left=28.
        box.content_margin_right=28.
        box.content_margin_top=13.
        box.content_margin_bottom=13.
        caption.add_theme_stylebox_override("normal",box)
        caption.add_theme_font_override("font",g.font)
        caption.add_theme_color_override("font_color",Color("fff5df"))
        caption.add_theme_font_size_override("font_size",25)
        caption.position=Vector2(44,get_viewport().get_visible_rect().size.y-104)
        g.camera.near=.22
    else:
        caption.free()
        g.aerial(true)
        g.guide.hide()
        g.player.hide()
        await wait_ticks(3)
        await snap("校区全景")
        g.aerial(false)
        g.guide.hide()
        g.player.hide()
    shots.append(["01_Library",0.,14.,62.,8.3])
    var indices=[35,0,34,1,5,7,8,21,10,14,19,18,16,33] if video else range(35)
    for idx in indices:
        var spec=shots[idx]
        var b=focus_by_name[spec[0]]
        var a=b[5]
        var center=Vector3(b[2][0],spec[4],b[2][1])
        var offset=Vector3(spec[1],spec[2]-spec[4],spec[3]).rotated(Vector3.UP,-a)
        if idx==10:center.y=6.
        g.camera.fov=58. if idx in [33,34] else 46.
        if video:
            var title=g.campus_data.places[int(b[1])-1][1]
            if idx==33:title+="   /   内场"
            if idx==34:title+="   /   教室"
            caption.text="%02d    "%int(b[1])+title
            caption.reset_size()
        var steps=([0,45,89] if preview else range(90)) if video else [0]
        for i in steps:
            var t=(i/89.-.5 if video else 0.)
            var theta=.153*t-.064 if idx==18 else .36*t
            g.camera.position=center+offset.rotated(Vector3.UP,theta)*(1.-.082*t)
            g.camera.look_at(center)
            g.camera.reset_physics_interpolation()
            if video:
                await RenderingServer.frame_post_draw
                var img=get_viewport().get_texture().get_image()
                if img.save_jpg(out+"/%04d.jpg"%frames,.954)!=OK:failed=true
                frames+=1
            else:
                await wait_ticks(3)
                await snap(spec[0]+("_room" if idx>=33 else ("_near" if idx>=29 else "")))
    logline("Views complete "+str(frames))
func wings():
    await wait_ticks(5)
    var count=0
    for item in ([] if OS.get_cmdline_user_args().has("--gallery") else g.campus_data.halls):
        g.teleport(item[4],item[5],item[3])
        g.test_run=true
        g.test_axis=Vector2.UP
        var axis=Vector2(item[1]-item[4],item[2]-item[5])
        var distance=axis.length()
        await wait_ticks(roundi((distance-.58)*12.)+3)
        var at=Vector2(g.player.position.x-item[1],g.player.position.z-item[2])
        expect(g.player.grounded and at.length()<1.25,"Walk inside "+item[0]+" offset %.2f"%at.length())
        g.test_axis=Vector2.DOWN
        await wait_ticks(roundi(distance*12.)+16)
        at=Vector2(g.player.position.x-item[1],g.player.position.z-item[2])
        expect(g.player.grounded and at.dot(-axis.normalized())>distance-1.42,"Exit "+item[0])
        g.test_axis=Vector2.ZERO
        count+=1
    g.respawn()
    await wait_ticks(6)
    var origin=g.player.position
    key(KEY_G)
    await wait_ticks(3)
    var view=g.viewer
    expect(view.open and view.boxes.size()==33,"All districts registered in building viewer")
    for n in range(1,34):
        view.select(n)
        await wait_ticks(2)
        var in_frame=true
        for k in range(8):
            var pt=view.boxes[n].get_endpoint(k)
            if not g.camera.is_position_in_frustum(pt):in_frame=false
        expect(in_frame and view.members[n].size()>0,"In frame %02d "%n+g.campus_data.places[n-1][1])
        await snap("%02d_"%n+g.campus_data.places[n-1][1])
    key(KEY_RIGHT)
    key(KEY_TAB)
    await wait_ticks(2)
    expect(view.index==1 and not view.solo,"View wrap / context")
    key(KEY_G)
    await wait_ticks(2)
    expect(not view.open and origin.distance_to(g.player.position)<.06,"Return to player")
    key(KEY_G)
    view.select(10)
    key(KEY_ENTER)
    await wait_ticks(4)
    var row=g.campus_data.places[9]
    expect(not view.open and absf(g.player.position.x-row[4])<.12,"Enter selected district")
    logline("WINGS TEST FAILED" if failed else "WINGS TEST PASSED")
    log_file.close()
