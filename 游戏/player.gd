extends CharacterBody3D

const WALK := 1.30
const RUN := 5.0
var model:Node3D
var anim:AnimationPlayer
var face:MeshInstance3D
var bones:Skeleton3D
var clip := ""
var phase := 0.0
var yaw := 0.0
var blink := 2.4
var smile := 0.1
var airborne := 0.0
var jump_buffer := 0.0
var coyote := 0.0
var landing := 0.0
var jumping := false
var waving := false
var grounded := false

const WALK_DISTANCE := 1.30
const RUN_DISTANCE := 3.00
var sprint_mix:=0.
var motion_mix:=0.
var turn_lean:=0.
var playing_time:=0.
var gait_frames:Dictionary={}
var pelvis_idx:int
var sternum:int
var head:int
var tails:Array[int]=[]
var plant_side=0.
var smooth_pose:Array[Quaternion]=[]
var smooth_center:=Vector3.ZERO
var remaining_blend:=0.
var pose_duration:=0.
var last_speed := 0.0
var travel := 0.0

func _ready():
    floor_snap_length=.13
    safe_margin=.002
    var shape=CollisionShape3D.new()
    var capsule=CapsuleShape3D.new()
    capsule.height=1.60
    capsule.radius=.216
    shape.shape=capsule
    shape.position.y=.80
    add_child(shape)
    model=preload("res://Sakura.glb").instantiate()
    add_child(model)
    anim=model.find_children("*","AnimationPlayer",true,false)[0]
    bones=model.find_children("*","Skeleton3D",true,false)[0]
    var ink=ShaderMaterial.new()
    ink.shader=preload("res://ink.gdshader")
    for obj in model.find_children("*","MeshInstance3D",true,false):
        var is_face="Expressions" in obj.name
        if is_face:face=obj
        for i in range(obj.mesh.get_surface_count()):
            var mat=ShaderMaterial.new()
            mat.shader=preload("res://character.gdshader")
            var original=obj.mesh.surface_get_material(i)
            var label=original.resource_name if original else ""
            var part=0
            if is_face or "Trim" in label:part=1
            elif "Porcelain" in label:part=2
            elif "PetalHair" in label:part=3
            elif "Broadcloth" in label:part=4
            if "Pins" in obj.name:part=5
            mat.set_shader_parameter("part",part)
            if not part in [1,3,5]:mat.next_pass=ink
            print(obj.name," ",label," ",part)
            obj.set_surface_override_material(i,mat)
        if DisplayServer.get_name()!="headless":obj.extra_cull_margin=1.0
    for key in ["Walk","Run","Idle","Fall"]:
        anim.get_animation(key).loop_mode=Animation.LOOP_LINEAR
    anim.callback_mode_process=AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL
    print("SAKURA ",bones.get_bone_count()," bones / ",anim.get_animation_list())
    pelvis_idx=bones.find_bone("Pelvis")
    sternum=bones.find_bone("Torso02")
    head=bones.find_bone("Cranium")
    for i in bones.get_bone_count():
        var label=bones.get_bone_name(i)
        if label.begins_with("Curl") or label.begins_with("Hair_End"):tails.append(i)
    # Cache the exported poses once. Both strides are sampled at the same
    # normalized phase, even while the Shift key changes mid-step.
    for key in ["Walk","Run","Idle"]:
        anim.play(key)
        var frames=[]
        var total=roundi(anim.current_animation_length*60.)
        for index in total:
            anim.seek(index/60.,true)
            var rotations=PackedVector4Array()
            for j in bones.get_bone_count():
                var q=bones.get_bone_pose_rotation(j)
                rotations.append(Vector4(q.x,q.y,q.z,q.w))
            frames.push_back([rotations,bones.get_bone_pose_position(pelvis_idx)])
        gait_frames[key]=frames
    print("Samples ",gait_frames.Walk.size()," / ",gait_frames.Run.size()," / ",gait_frames.Idle.size())
    pose("Idle",0.)
    anim.advance(0.)
    expressions(.01)

func reset_at(pos:Vector3,heading:float):
    position=pos
    velocity=Vector3.ZERO
    model.rotation.y=heading
    airborne=0.
    jump_buffer=0.
    coyote=0.
    jumping=false
    grounded=false
    waving=false
    landing=0.
    last_speed=0.
    motion_mix=0.
    sprint_mix=0.
    turn_lean=0.
    remaining_blend=0.
    phase=0.
    plant_side=0.
    clip=""
    pose("Idle",0.)
    anim.advance(0.)
    reset_physics_interpolation()

func expressions(dt):
    blink-=dt
    if blink<-.16:blink=randf_range(2.65,5.2)
    var lid=smoothstep(0.,.060,-blink)*(1.-smoothstep(.070,.156,-blink))
    smile=move_toward(smile,1. if waving else .16+.21*sprint_mix,dt*3.8)
    face.set_blend_shape_value(face.find_blend_shape_by_name("Blink"),lid)
    face.set_blend_shape_value(face.find_blend_shape_by_name("Smile"),smile)

func pose(key:String,fade:float):
    if clip==key:return
    if fade>0. and not clip.is_empty():
        # Snapshot the actual outgoing pose, including the stride blend and any bank.
        smooth_pose.clear()
        for i in bones.get_bone_count():smooth_pose.append(bones.get_bone_pose_rotation(i))
        smooth_center=bones.get_bone_pose_position(pelvis_idx)
        remaining_blend=fade
        pose_duration=fade
    clip=key
    anim.speed_scale=1.
    anim.play(key,0.)

func soften(dt:float):
    if remaining_blend<=0.:return
    remaining_blend=maxf(0.,remaining_blend-dt)
    var outgoing=smoothstep(0.,pose_duration,remaining_blend)
    var center=bones.get_bone_pose_position(pelvis_idx)
    bones.set_bone_pose_position(pelvis_idx,center.lerp(smooth_center,outgoing))
    for i in bones.get_bone_count():
        var q=bones.get_bone_pose_rotation(i)
        bones.set_bone_pose_rotation(i,q.slerp(smooth_pose[i],outgoing).normalized())

func sample_pose(key:String,at:float)->Array:
    var bank=gait_frames[key]
    var x=fposmod(at,1.)*bank.size()
    var a=int(x)%bank.size()
    var b=(a+1)%bank.size()
    var f=x-floor(x)
    var q:PackedVector4Array=bank[a][0]
    var r:PackedVector4Array=bank[b][0]
    var angles:Array[Quaternion]=[]
    for i in q.size():
        var u=q[i]
        var v=r[i]
        angles.append(Quaternion(u.x,u.y,u.z,u.w).slerp(Quaternion(v.x,v.y,v.z,v.w),f))
    return [angles,bank[a][1].lerp(bank[b][1],f)]

func locomotion(dt,dist,angular_velocity):
    var target=smoothstep(WALK-.12,RUN-.20,last_speed)
    var goal=clampf(last_speed/WALK,0.,1.)
    if last_speed<.065:goal=0.
    if motion_mix<.0001 and goal>0.:
        turn_lean=0.
        # Start in passing position with the supporting foot under the body.
        phase=plant_side+.194
    motion_mix=move_toward(motion_mix,goal,dt*(7.4 if goal>motion_mix else 5.2))
    sprint_mix=move_toward(sprint_mix,target,dt*5.45)
    var stride=lerpf(WALK_DISTANCE,RUN_DISTANCE,sprint_mix)
    phase=fposmod(phase+dist/stride,1.)
    if motion_mix>.20:plant_side=.5 if phase<.5 else 0.
    var active=motion_mix>.001 or last_speed>.08
    var key=("Run" if sprint_mix>.47 else "Walk") if active else "Idle"
    var transition=clip in ["Wave","Land","Jump","Fall"]
    if transition:
        pose(key,.15 if clip=="Wave" else .104)
    if not active:
        pose("Idle",.075)
        anim.seek(fposmod(playing_time,4.),true)
        anim.advance(0.)
        return
    if clip!=key:pose(key,0.)
    anim.seek(phase*anim.current_animation_length,true)
    anim.advance(0.)
    var base=sample_pose("Idle",playing_time/4.)
    var a=sample_pose("Walk",phase)
    var b=sample_pose("Run",phase)
    var weight=smoothstep(0.,1.,motion_mix)
    var center=a[1].lerp(b[1],sprint_mix)
    bones.set_bone_pose_position(pelvis_idx,base[1].lerp(center,weight))
    turn_lean=lerpf(turn_lean,clampf(angular_velocity*.044,-.34,.34),1.-exp(-dt*12.))
    for i in bones.get_bone_count():
        var q:Quaternion=base[0][i].slerp(a[0][i].slerp(b[0][i],sprint_mix),weight)
        # Local Y follows the length of the spine. Keep the eyes on the next turn.
        if i==sternum:q=q*Quaternion(Vector3.UP,turn_lean*.61)*Quaternion(Vector3.BACK,-turn_lean*.33)
        if i==head:q=q*Quaternion(Vector3.UP,turn_lean*.56)
        if i in tails:q=q*Quaternion(Vector3.BACK,-turn_lean*1.48)
        bones.set_bone_pose_rotation(i,q.normalized())

func greet():
    if grounded and last_speed<.10 and not waving:
        waving=true
        pose("Wave",.16)

func jump():
    jump_buffer=.145

func step(dt:float,stick:Vector2,sprint:bool):
    playing_time+=dt
    var previous_yaw=model.rotation.y
    var input_dir=Vector3(stick.x,0,stick.y).normalized().rotated(Vector3.UP,yaw)
    var moving=input_dir.length_squared()>.1
    if moving:waving=false
    var h=Vector3(velocity.x,0,velocity.z)
    if moving:
        var aim=atan2(input_dir.x,input_dir.z)
        model.rotation.y=rotate_toward(model.rotation.y,aim,dt*(12.0 if h.length()<1.4 else 8.9))
        var v=Vector3(sin(model.rotation.y),0,cos(model.rotation.y))
        # Brake into tight reversals instead of moving backwards during the turn.
        var alignment=smoothstep(-.35,.68,v.dot(input_dir))
        var target_velocity=v*(RUN if sprint else WALK)*alignment
        # Spend acceleration on tangential braking once blocked by a solid wall.
        if is_on_wall() and grounded:
            var normal=get_wall_normal()
            normal.y=0.
            normal=normal.normalized()
            var into=-target_velocity.dot(normal)
            if into>.12:target_velocity+=normal*(into-.09)
        h=h.move_toward(target_velocity,dt*(14.8 if grounded else 6.))
    else:
        h=h.move_toward(Vector3.ZERO,dt*(17.8 if grounded else 7.5))
    velocity.x=h.x
    velocity.z=h.z
    if grounded:coyote=.095
    else:coyote-=dt
    if coyote>0. and jump_buffer>0.:
        velocity.y=5.05
        jumping=true
        waving=false
        jump_buffer=0.
        coyote=0.
        landing=0.
        pose("Jump",.135)
    elif not grounded:velocity.y=maxf(-16.,velocity.y-14.5*dt)
    else:velocity.y=-.24
    jump_buffer-=dt
    var previous=position
    move_and_slide()
    var dist=Vector2(position.x-previous.x,position.z-previous.z).length()
    last_speed=dist/dt
    travel+=dist
    grounded=is_on_floor()
    if grounded:
        if airborne>.13:
            landing=.055 if moving else .27
            jumping=false
        airborne=0.
    else:airborne+=dt
    if not grounded and (jumping or airborne>.04):
        if velocity.y<-.35:pose("Fall",.13)
        anim.advance(dt)
    elif landing>0.:
        pose("Land",.085)
        landing-=dt
        if moving:
            landing=minf(landing,.048)
            phase=plant_side-.087
            motion_mix=.94
            sprint_mix=smoothstep(1.3,4.8,last_speed)
        else:
            sprint_mix=0.
            motion_mix=0.
        anim.advance(dt)
    elif waving:
        if not anim.is_playing() or anim.current_animation_position>2.32:
            waving=false
            pose("Idle",.18)
        anim.advance(dt)
    else:
        locomotion(dt,dist,angle_difference(previous_yaw,model.rotation.y)/dt)
    soften(dt)
    expressions(dt)
