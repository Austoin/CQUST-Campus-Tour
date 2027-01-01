extends Control
const DARK=Color("273c45")
const PAPER=Color("fffaf0")
const ROSE=Color("a43751")
const MUTED=Color("61767b")
const GOLD=Color("ffc769")
var game
var hotspots=[]
var page=0
var pages=[]
var rows=[]
var msg=""
var ttl=0.
var map_ratio=.93
var mid=Vector2.ZERO
var pointer=Vector2.ZERO
var area=""
var book_rect=Rect2()
var lift_rows=[]
func _ready():
    mouse_filter=Control.MOUSE_FILTER_IGNORE
    set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
func notify(txt):
    msg=txt
    ttl=2.3
func _process(dt):ttl=maxf(0.,ttl-dt)
func panel(rect:Rect2,c:Color,r=12,border=Color.TRANSPARENT):
    var shape=StyleBoxFlat.new()
    shape.bg_color=c
    shape.set_corner_radius_all(r)
    if border.a:
        shape.set_border_width_all(1)
        shape.border_color=border
    shape.shadow_color=Color("1224322a")
    shape.shadow_size=6
    shape.shadow_offset=Vector2(0,3)
    draw_style_box(shape,rect)
func txt(s,xy,fs,c=PAPER,align=0):
    var x=xy.x
    if align:x-=game.font.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,fs).x*align*.5
    draw_string(game.font,Vector2(x,xy.y).round(),s,HORIZONTAL_ALIGNMENT_LEFT,-1,fs,c)
func blossom(o,r,c):
    for i in 5:
        var a=i*TAU/5
        var petal=PackedVector2Array()
        for p in [Vector2(-.19,-.12),Vector2(-.35,-.61),Vector2(-.26,-1),Vector2(-.04,-.87),Vector2(.13,-1.07),Vector2(.33,-.78),Vector2(.29,-.42),Vector2(.06,-.11)]:
            petal.append(o+p.rotated(a)*r)
        draw_colored_polygon(petal,c)
    draw_circle(o,r*.18,GOLD)
func arrow(o,r,ang):
    var pts=PackedVector2Array()
    for v in [Vector2(0,-1.1),Vector2(.69,.85),Vector2(0,.5),Vector2(-.69,.85)]:
        pts.append(o+v.rotated(ang)*r)
    draw_colored_polygon(pts,ROSE)
    pts.append(pts[0])
    draw_polyline(pts,Color.WHITE,1.75,true)
func location():
    var nearest=INF
    var label=""
    for row in game.campus_data.places:
        var dist=pointer.distance_to(Vector2(row[2],row[3]))
        if dist<nearest:
            label=row[1]
            nearest=dist
    for row in game.campus_data.gates:
        if pointer.distance_to(Vector2(row[1],row[2]))<22.:return row[0]
    for key in ["湖心岛","通惠桥","桃花山","红豆岭","李子坪"]:
        var pt=game.campus_data.landmarks[key]
        if pointer.distance_to(Vector2(pt[0],pt[1]))<24.:return key
    for hall in game.campus_data.halls:
        if pointer.distance_to(Vector2(hall[1],hall[2]))<10.:return hall[0]
    return label
func radar():
    var o=Vector2(size.x-101,106)
    draw_circle(o,76,Color("192f3c62"))
    draw_circle(o,73,Color("273d47ea"))
    draw_arc(o,72,0,TAU,96,Color("fff9e4be"),1.4,true)
    draw_arc(o,64,0,TAU,96,Color("fff9e440"),1.,true)
    draw_arc(o,32,0,TAU,64,Color("fff9e437"),1.,true)
    var rot=game.yaw+game.orbit
    for row in game.campus_data.paths:
        var pts=row[0]
        for i in range(1,pts.size()):
            var a=(Vector2(pts[i-1][0],pts[i-1][1])-pointer).rotated(rot)*.73
            var b=(Vector2(pts[i][0],pts[i][1])-pointer).rotated(rot)*.73
            var p=Geometry2D.get_closest_point_to_segment_uncapped(Vector2.ZERO,a,b)
            if p.length()>61:continue
            var half=sqrt(maxf(0.,61.*61.-p.length_squared()))
            var v=(b-a).normalized()
            var lo=maxf(a.dot(v),-half)
            var hi=minf(b.dot(v),half)
            if hi>lo:draw_line(o+p+v*lo,o+p+v*hi,Color("bbdace72"),maxf(1.1,row[1]*.56),true)
    for i in range(5):
        if game.found[i]:continue
        var p=game.bells[i].position
        var d=(Vector2(p.x,p.z)-pointer).rotated(rot)*.73
        var item=o+d.limit_length(60.)
        draw_circle(item,5,Color("b47237"))
        draw_circle(item,3.7,GOLD)
    arrow(o,11.,game.orbit)
    panel(Rect2(o+Vector2(-44,55),Vector2(88,30)),PAPER,15)
    txt("M   地图",o+Vector2(0,76),15,DARK,1)
func footer():
    var buttons=[["WASD","移动",136],["Shift","跑步",125],["空格","跳跃",112],["E","挥手",86],["拖动 / 滚轮","镜头",159],["V","视角切换",123],["C","跟随",86],["R","重置",89],["H","隐藏",75]]
    var w=1025.
    var k=minf((size.x-32.)/w,1.)
    draw_set_transform(Vector2((size.x-w*k)/2,size.y-74*k),0.,Vector2(k,k))
    panel(Rect2(0,0,w,51),Color("203441d4"),25,Color("fff5de4d"))
    var x=22.
    for item in buttons:
        var wid=game.font.get_string_size(item[0],HORIZONTAL_ALIGNMENT_LEFT,-1,15).x+17
        panel(Rect2(x,12,wid,27),Color("fff8eeef"),7)
        txt(item[0],Vector2(x+wid*.5,31),15,DARK,1)
        txt(item[1],Vector2(x+wid+9,32),16)
        x+=item[2]
    draw_set_transform(Vector2.ZERO,0,Vector2.ONE)
func project(v):return mid+Vector2(v[0],v[1])*map_ratio
func poly(path,c,edge=false):
    var p=PackedVector2Array()
    for v in path:p.append(project(v))
    draw_colored_polygon(p,c)
    if edge:
        p.append(p[0])
        draw_polyline(p,Color("ffffffad"),1.1,true)
func choose(p):
    if not book_rect.has_point(p):game.show_map=false
    for tab in pages:
        if tab[0].has_point(p):
            page=tab[1]
            queue_redraw()
            return
    for row in rows:
        if row[0].has_point(p):
            var item=row[1]
            game.teleport(item[2],item[3],item[4])
            notify("已抵达   ·   "+item[1])
            return
    for pair in hotspots:
        if p.distance_to(pair[0])<pair[1]:
            game.teleport(pair[2],pair[3],pair[4])
            notify("已抵达   ·   "+pair[5])
            return
func atlas():
    var data=game.campus_data
    draw_rect(Rect2(Vector2.ZERO,size),Color("102430ad"))
    var base=minf((size.x-70)/1010.,(size.y-56)/798.)
    map_ratio=minf(685./data.extent[2],621./data.extent[3])*base
    mid=size*.5+Vector2(-141,16)*base-Vector2(data.extent[0],data.extent[1])*map_ratio
    book_rect=Rect2(size*.5-Vector2(505,399)*base,Vector2(1010,798)*base)
    panel(book_rect,PAPER,20)
    var origin=book_rect.position
    var hover=get_local_mouse_position()
    var fs=maxi(12,roundi(base*17))
    blossom(origin+Vector2(44,45)*base,17*base,ROSE)
    txt("重庆科技大学    /    虎溪校区",origin+Vector2(76,53)*base,roundi(25*base),DARK)
    txt("B   鸟瞰       M  或  Esc   收起",origin+Vector2(976,52)*base,fs,ROSE,2)
    draw_line(origin+Vector2(26,80)*base,origin+Vector2(982,80)*base,Color("d6d8c8"),1.5,true)
    poly(data.outline,Color("b6d39d"),true)
    for g in data.parks:poly(g,Color("f6e9ce"))
    for g in data.lakes:poly(g,Color("63b5c3"))
    poly(data.island,Color("99c886"),true)
    for row in data.paths:
        if int(row[2])==2:continue
        var path=PackedVector2Array()
        for v in row[0]:path.append(project(v))
        draw_polyline(path,Color("f9f1dc") if int(row[2])==0 else Color("ecc595"),maxf(1.5,row[1]*map_ratio),true)
    for g in data.fields:poly(g,Color("dd896e"),true)
    for row in data.blocks:poly(row[0],Color("bc7656") if row[1]=="tile" else Color("939c95"),true)
    for label in ["灵秀湖","湖心岛","桃花山","红豆岭","李子坪","毓秀湖","连秀湖"]:
        txt(label,project(data.landmarks[label]),fs-3,DARK,1)
    hotspots=[]
    pages=[]
    rows=[]
    var side=origin+Vector2(737,133)*base
    txt("选个地点出发",side,roundi(24*base),ROSE)
    txt("点击编号出发，滚轮翻页",side+Vector2(0,31)*base,fs,MUTED)
    var n=0
    for row in data.places:
        var p=project([row[2],row[3]])
        var color=ROSE if hover.distance_to(p)<16.*base else (DARK if int(row[0]-1)/11==page else Color("486663"))
        draw_circle(p,14.5*base,PAPER)
        draw_circle(p,13.*base,color)
        txt(str(int(row[0])),p+Vector2(0,5.3)*base,roundi(14*base),PAPER,1)
        hotspots.append([p,15.*base,row[4],row[5],row[6],row[1]])
    var targets=[]
    for id in range(1+11*page,mini(12+11*page,data.places.size()+1)):
        var row=data.places[id-1]
        targets.append([str(id).pad_zeros(2),row[1],row[4],row[5],row[6]])
    var island=data.landmarks["湖心岛"]
    targets.append(["◇","湖心岛",island[0],island[1],0.])
    for j in range(3):
        var tab=Rect2(side+Vector2(79*j-6,541)*base,Vector2(72,36)*base)
        panel(tab,ROSE if page==j else Color("e8e8db"),8)
        txt("%02d–%02d"%[j*11+1,j*11+11],tab.get_center()+Vector2(0.,5.)*base,fs-2,PAPER if page==j else DARK,1)
        pages.append([tab,j])
    for g in data.gates:
        var p=project([g[1],g[2]])+Vector2(0.,-24.)*base
        panel(Rect2(p-Vector2(25,14)*base,Vector2(50,27)*base),ROSE,9)
        txt(g[0],p+Vector2(0,6)*base,fs,PAPER,1)
        hotspots.append([p,19*base,g[1],g[2],g[3],g[0]])
    for item in targets:
        var xy=side+Vector2(0,69+39*n)*base
        var rec=Rect2(xy-Vector2(10,25)*base,Vector2(239,36)*base)
        if rec.has_point(hover):draw_rect(rec,Color("f6dfdc"))
        txt(item[0],xy,fs,ROSE)
        txt(item[1],xy+Vector2(43,0)*base,fs,DARK)
        txt("›",xy+Vector2(210,0)*base,fs,MUTED)
        rows.append([rec,item])
        n+=1
    for i in range(5):
        if not game.found[i]:
            var q=project(data.bells[i])+Vector2(10,8)*base
            draw_circle(q,6.6*base,Color("99642a"))
            draw_circle(q,5.*base,GOLD)
    arrow(mid+pointer*map_ratio,11.*base,-game.yaw)
    txt("▲  当前位置       ●  未收集的风铃       左右键翻页",origin+Vector2(40,768)*base,fs-1,MUTED)
    txt("虎溪校区   ·   漫游编号",origin+Vector2(969,768)*base,fs-1,MUTED,2)
func _draw():
    if not game or not game.ready_done:return
    pointer=Vector2(game.player.position.x,game.player.position.z)
    if game.viewer.open:
        var v=game.viewer
        var entry=game.campus_data.places[v.index-1]
        panel(Rect2(22,22,331,60),PAPER,16)
        txt("%02d"%v.index,Vector2(42,62),26,ROSE)
        txt(entry[1],Vector2(93,61),22,DARK)
        txt("分栋" if v.solo else "校景",Vector2(324,60),15,MUTED,2)
        var k=minf(1.,(size.x-48.)/1055.)
        draw_set_transform(Vector2((size.x-1055*k)/2.,size.y-73*k),0.,Vector2(k,k))
        panel(Rect2(0,0,1055,51),Color("203441e7"),20)
        txt("←  →    换楼       左键旋转       右键平移       滚轮缩放       C  复位       Tab  切换校景       Enter  前往       G  返回",Vector2(527,33),17,PAPER,1)
        draw_set_transform(Vector2.ZERO,0.,Vector2.ONE)
        return
    if game.locked_view:
        panel(Rect2(24,24,311,53),PAPER,18)
        blossom(Vector2(57,51),15.,ROSE)
        txt("重庆科技大学   /   虎溪校区",Vector2(84,58),19,DARK)
        panel(Rect2(size.x-304,size.y-69,278,44),Color("243b49eb"),17)
        txt("B   返回漫游       M   地图选点",Vector2(size.x-165,size.y-40),17,PAPER,1)
        for row in game.campus_data.places:
            var pt=game.camera.unproject_position(Vector3(row[2],12. if int(row[0]) not in [3,20,23] else .1,row[3]))
            draw_circle(pt,13.,Color("fff9e8e4"))
            draw_circle(pt,11.7,Color("1b7498ef"))
            txt(str(int(row[0])),pt+Vector2(0,5),14,Color.WHITE,1)
        for gate in game.campus_data.gates:
            var pt=game.camera.unproject_position(Vector3(gate[1],7.,gate[2]))
            panel(Rect2(pt-Vector2(23,13),Vector2(46,25)),ROSE,10)
            txt(gate[0],pt+Vector2(0,5),14,PAPER,1)
        var loc=game.camera.unproject_position(game.player.global_position)
        draw_circle(loc,12.,PAPER)
        arrow(loc,9.,-game.yaw)
        return
    if game.show_map:
        atlas()
        return
    if game.library.menu:
        lift_menu()
        return
    area=location()
    panel(Rect2(27,27,254,84),Color("fffaf1f1"),20)
    blossom(Vector2(59,58),18.,ROSE)
    txt("重科漫游",Vector2(88,67),26,DARK)
    txt("虎溪校区   /   "+area,Vector2(47,96),16,MUTED)
    panel(Rect2(27,171,193,38),Color("253c4ae1"),18)
    txt("G    分栋查看",Vector2(45,197),16)
    panel(Rect2(27,122,193,39),Color("253c4ae1"),19)
    txt("风铃",Vector2(45,148),16)
    for i in 5:
        var p=Vector2(101+23*i,142)
        draw_circle(p,7.1,Color("fff2d9"),false,1.3,true)
        if game.found[i]:blossom(p,7.7,GOLD)
    if game.library.inside:
        panel(Rect2(size.x-265,27,238,86),Color("233b49ee"),17)
        txt(game.library.label(game.library.level),Vector2(size.x-244,62),21)
        txt("F   电梯选层       M   地图",Vector2(size.x-244,93),16,GOLD)
    else:radar()
    footer()
    if ttl>0.:
        panel(Rect2(size.x/2-185,36,370,55),ROSE,28)
        txt(msg,Vector2(size.x/2,71),19,PAPER,1)

func lift_menu():
    var lib=game.library
    lift_rows.clear()
    draw_rect(Rect2(Vector2.ZERO,size),Color("15263586"))
    var k=minf(1.,(size.y-42.)/538.)
    var origin=size*.5-Vector2(202,269)*k
    draw_set_transform(origin,0,Vector2(k,k))
    panel(Rect2(0,0,404,538),PAPER,21)
    blossom(Vector2(40,41),16.,ROSE)
    txt("图书馆    /    电梯",Vector2(69,50),23,DARK)
    txt("Esc   关闭",Vector2(374,49),15,MUTED,2)
    draw_line(Vector2(24,76),Vector2(380,76),Color("d6d8c8"),1.4)
    for i in range(7,-1,-1):
        var pos=Vector2(23,89+(7-i)*50)
        var hit=Rect2(origin+pos*k,Vector2(358,45)*k)
        lift_rows.append([hit,i])
        var here=i==lib.level
        var hover=hit.has_point(get_local_mouse_position())
        if here or hover:panel(Rect2(pos,Vector2(358,45)),ROSE if here else Color("f5e3da"),9)
        var tone=PAPER if here else DARK
        txt("B1" if i==0 else str(i)+"F",pos+Vector2(18,30),20,tone)
        txt(lib.info.names[i],pos+Vector2(83,30),19,tone)
        if here:txt("当前",pos+Vector2(260,29),15,PAPER,2)
        panel(Rect2(pos+Vector2(299,9),Vector2(37,27)),PAPER,7,Color("d5d7c9"))
        txt(str(i),pos+Vector2(317,29),15,ROSE,1)
    txt("点击楼层或按数字键选择，0 前往地下车库",Vector2(202,515),15,MUTED,1)
    draw_set_transform(Vector2.ZERO,0,Vector2.ONE)
