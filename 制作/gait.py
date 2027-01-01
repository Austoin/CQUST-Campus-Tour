"""Absolute rest-space gait authoring. Blender forward = -Y. Dimensions in metres."""
import bpy
from math import sin,cos,pi,sqrt,atan2,radians,degrees
from mathutils import Quaternion, Vector
R=bpy.data.objects['Sakura_Rig']
S=bpy.context.scene
B=R.pose.bones
bones=R.data.bones
dirs=[(1,'.L'),(-1,'.R')]
Q0=Quaternion()
def rx(a):return Quaternion((1,0,0),radians(a))
def ry(a):return Quaternion((0,1,0),radians(a))
def rz(a):return Quaternion((0,0,1),radians(a))
def norm(x):return max(0.,min(1.,x))
def smooth(x):
    t=norm(x)
    return t*t*(3-2*t)
def curve(t,keys):
    # Piecewise cubic Hermite with specified endpoint velocities (per cycle).
    if t<=keys[0][0]:return keys[0][1]
    for a,b in zip(keys,keys[1:]):
        if t<=b[0]:
            h=b[0]-a[0]
            x=(t-a[0])/h
            return a[1]+(b[1]-a[1])*smooth(x)+h*x*(1-x)*((1-x)*a[2]-x*b[2])
    return keys[-1][1]
def rotate(n,q):
    p=B[n]
    r=p.bone.matrix_local.to_quaternion()
    par=world.get(p.parent.name,Q0) if p.parent else Q0
    local=r.inverted()@par.inverted()@q@r
    local.normalize()
    if local.w<0:local.negate()
    p.rotation_quaternion=local
    world[n]=q
def aim(n,v):
    b=bones[n]
    return (b.tail_local-b.head_local).rotation_difference(v.normalized())
# Distances are for a full left-to-left cycle, at 60 samples per second.
STRIDE=(1.30,3.00)
FRAMES=(60,36)
def anchor(t,run):
    # Ankle arc round the heel, followed by a planted toe box on push-off.
    if run:
        a=curve(t,[(0,-6,100),(.047,0,0),(.129,0,0),(.233,48,520)])
    else:
        a=curve(t,[(0,-15,76),(.095,0,0),(.396,0,0),(.579,48,417)])
    d=(.232 if run else .315)-STRIDE[run]*t
    x=radians(a)
    pivot,h=(.0876,.0793) if a>=0 else (-.045,.1008)
    return d+pivot*(1-cos(x))+h*sin(x),.1008+pivot*sin(x)-h*(1-cos(x)),a,0.
def foot(t,run):
    end=.233 if run else .579
    if t<=end:return anchor(t,run)
    f,z,a,_=anchor(end,run)
    f0,z0,a0,_=anchor(0,run)
    if run:
        # Toe-off, full stretch in flight, recovery behind the body, knee lead, paw-back.
        f=curve(t,[(end,f,-2.01),(.388,-.564,-.74),(.458,-.593,0),(.518,-.569,.84),(.604,-.426,2.52),(.73,-.033,3.35),(.85,.270,1.76),(.92,.338,0),(1,f0,-2.83)])
        z=curve(t,[(end,z,.92),(.301,.251,2.02),(.395,.424,1.41),(.515,.546,1.13),(.596,.603,0),(.703,.468,-1.99),(.829,.254,-1.59),(.947,.143,-.82),(1,z0,-.67)])
        a=curve(t,[(end,a,480),(.433,88,0),(.564,77,-139),(.685,52,-258),(.834,11,-227),(.945,-9,0),(1,a0,100)])
        return f,z,a,a*smooth((t-end)/.132)*.91
    f=curve(t,[(end,f,-.47),(.613,-.359,0),(.697,-.220,2.85),(.792,.080,2.99),(.875,.263,1.52),(.937,.310,0),(1,f0,-1.18)])
    z=curve(t,[(end,z,.19),(.666,.211,0),(.76,.171,-.5),(.861,.141,-.16),(.928,.134,-.184),(1,z0,-.24)])
    a=curve(t,[(end,a,417),(.63,56,0),(.724,31,-330),(.838,2,-210),(.955,-17,0),(1,a0,76)])
    return f,z,a,a*smooth((t-end)/.13)*.97
def pose(t,run):
    world.clear()
    ph=t*2*pi
    step=(2*t)%1.
    if run:
        hip=curve(step,[(0,.747,-.30),(.223,.696,0),(.441,.722,.24),(.551,.749,.27),(.791,.805,0),(1,.747,-.30)])
    else:
        hip=curve(step,[(0,.782,-.092),(.192,.770,0),(.465,.805,.146),(.59,.814,0),(.79,.800,-.095),(.925,.785,-.058),(1,.782,-.092)])
    roll=sin(ph+.13)
    yaw=cos(ph+.095)
    lateral=(.017 if run else .036)*roll
    advance=(.060 if run else .003)+(.008 if run else .003)*sin(ph*2-.13)
    dip=cos(2*ph-1.45)
    tilt=(3.8 if run else 4.6)*roll
    turn=-(12.5 if run else 9.4)*yaw
    pq=rz(turn)@ry(-tilt)@rx((17+1.6*dip) if run else 2.6)
    data={}
    lengths=[bones[n+'.L'].length for n in ('Thigh','Shin')]
    l,m=lengths
    for s,e in dirs:
        u=(t+(0 if s==1 else .5))%1.
        f,z,a,toe=foot(u,run)
        offset=pq@(bones['Thigh'+e].head_local-bones['Pelvis'].head_local)
        ank=Vector((s*((.038 if run else .044)+(.034 if run else .020)*smooth((u-.4)/.24)*(1-smooth((u-.76)/.20))),-f+.060*run,z))
        # Limit lift when reaching a distant heel instead of stretching the leg.
        hip_pos=Vector((lateral,advance,hip-.0132))+offset
        hmax=sqrt(max(.01,(l+m-.0035)**2-(hip_pos.x-ank.x)**2-(hip_pos.y-ank.y)**2))
        if run and .233<u<.58:
            # Smooth polar leg recovery after push-off. Unreachable swing targets
            # must never pull down the weight-bearing leg or flatten the flight arc.
            alpha=smooth((u-.233)/.074)*(1-smooth((u-.452)/.122))
            ang=curve(u,[(.233,34,170),(.318,44,97),(.410,57,120),(.518,72,85),(.59,77,0)])
            bend=curve(u,[(.233,25,-164),(.276,16,0),(.34,21,154),(.414,39,238),(.502,68,405),(.59,101,280)])
            size=sqrt(l*l+m*m+2*l*m*cos(radians(bend))-(ank.x-hip_pos.x)**2)
            tar=Vector((ank.x,hip_pos.y+size*sin(radians(ang)),hip_pos.z-size*cos(radians(ang))))
            ank=ank.lerp(tar,alpha)
            if (ank-hip_pos).length>l+m-.004:
                ank=hip_pos+(ank-hip_pos).normalized()*(l+m-.004)
        elif run and .58<=u<.90:
            pass
        else:
            hip=min(hip,ank.z+hmax-offset.z+.0132)
        if run and .504<u<.905:
            # Swing is timed in angular space so the folded knee cannot whip through
            # the body when the ankle is closest to the seat.
            alpha=smooth((u-.504)/.072)*(1-smooth((u-.832)/.073))
            thigh=radians(curve(u,[(.504,-35.,92),(.56,-24,313),(.64,8,454),(.721,45,396),(.798,61.5,0),(.871,51,-294),(.905,43,-112)]))
            shin=radians(curve(u,[(.504,-103,-285),(.59,-119.,0),(.657,-106.,334),(.76,-57.,523),(.849,-9,466),(.905,9,154)]))
            ank.y+=alpha*(hip_pos.y-l*sin(thigh)-m*sin(shin)-ank.y)
            ank.z+=alpha*(hip_pos.z-l*cos(thigh)-m*cos(shin)-ank.z)
        data[e]=(ank,offset,a,toe)
    pelvis=Vector((lateral,advance,hip-.0132))
    B['Pelvis'].location=bones['Pelvis'].matrix_local.to_quaternion().inverted()@(pelvis-bones['Pelvis'].head_local)
    rotate('Root',Q0)
    rotate('Pelvis',pq)
    thigh_angles={}
    for s,e in dirs:
        ank,offset,a,toe=data[e]
        start=pelvis+offset
        axis=ank-start
        d=axis.length
        axis.normalize()
        k=(l*l-m*m+d*d)/(2*d)
        pole=Vector((s*.047,-1,0))
        pole=(pole-axis*pole.dot(axis)).normalized()
        knee=start+axis*k+pole*sqrt(max(0,l*l-k*k))
        rotate('Thigh'+e,aim('Thigh'+e,knee-start))
        rotate('Shin'+e,aim('Shin'+e,ank-knee))
        rotate('Ankle'+e,rz(s*2.6)@rx(a))
        rotate('Toes'+e,rz(s*2.6)@rx(toe))
        thigh_angles[e]=degrees(atan2(start.y-knee.y,start.z-knee.z))
    # Chest counterrotation and delayed head stabilization.
    chest=(15.2 if run else 9.6)*cos(ph-.22)
    lean=(35.+2.35*dip if run else 4.7+1.12*dip)
    for n,j in [('Waist',.40),('Torso01',.76),('Torso02',1.)]:
        rotate(n,rz(turn+(chest-turn)*j)@ry(tilt*(j*1.68-1))@rx(lean*(.47+.53*j)))
    rotate('Neck',rz(chest*.56)@ry(tilt*.39)@rx(lean*.58))
    rotate('Cranium',rz(chest*.145)@ry(tilt*.20)@rx((11.2 if run else .2)+(1.45 if run else .75)*sin(2*ph-.82)))
    for s,e in dirs:
        theta=ph+(pi if s<0 else 0)
        lift=thigh_angles[e]
        other=thigh_angles['.R' if s>0 else '.L']
        # Split at the side seam, flare the front as the knee drives up.
        # Dissipate the drive down through the front pleats and leave the back in the slipstream.
        front=max(3.,(lift-3)*.89,other*.26)+1.8*sin(2*ph-1.22)
        rear=max(4.,-lift*.77)+(9. if run else 2.1)+2.4*sin(2*ph-2.15)
        rotate('Skirt'+e,rz(turn*.56)@ry(-s*(3.6+1.85*run)-tilt*.55)@rx(-front))
        rotate('SkirtBack'+e,rz(turn*.61)@ry(-s*3.4-tilt*.55)@rx(rear))
        pulse=cos(theta-.18)
        q=rz(chest)@ry(s*(.7+2.85*pulse)+tilt*.65)@rx(lean)
        rotate('Clavicle'+e,q)
        # Place the elbow behind the rib cage, then lead the next swing with the elbow.
        # Each distal joint is phased later; both arms do not straighten at once.
        if run:
            upper=-22-58.5*cos(theta+.06)-2.3*sin(2*theta-.18)
            lower=upper+76-23.0*cos(theta-.41)-6.8*sin(theta+.27)
            out=.385+.105*pulse
            cross=.06+.335*(1-pulse)*.5
            hand=lower-3.3-5.2*sin(theta-.40)
        else:
            upper=-6.9-21.2*cos(theta-.05)-1.7*sin(2*theta+.21)
            lower=upper+18.8-6.5*cos(theta-.46)-4.0*sin(theta-.12)
            out=.324+.036*sin(theta-.15)
            cross=-.06-.12*(.5+.5*sin(theta-.4))
            hand=lower-7.5-5.1*sin(theta-.47)
        rotate("Arm"+e,rx(-upper)@ry(s*(15.94-degrees(atan2(out,1.)))))
        rotate("Forearm"+e,rx(-lower)@ry(s*(27.80+degrees(atan2(cross,1.)))))
        wrist=rx(-hand)@ry(s*(28.24+degrees(atan2(cross,1.))))
        rotate("Wrist"+e,wrist)
        for i,digit in enumerate(('Index','Middle','Ring','Little')):
            bend=(67 if run else 16)+i*3.7+3.*sin(theta-.54)
            rotate(digit+'.1'+e,wrist@ry(s*bend))
            rotate(digit+'.2'+e,wrist@ry(s*(bend+(74 if run else 22))))
        for j in (1,2):
            digit='Thumb.'+str(j)+e
            target=Vector((-.024*s,-.012,-.036)) if j==1 else Vector((.007*s,.027,-.023))
            rotate(digit,wrist@(aim(digit,target) if run else rx(-j*5)))
        rotate('Tail'+e,world['Cranium']@rx((25 if run else 6.6)+(6 if run else 3.6)*sin(2*ph-1.19+.10*s))@ry(-s*5+4*sin(ph-.4)))
        rotate('Curl'+e,world['Tail'+e]@rx((9 if run else 2.5)+(6 if run else 4)*sin(2*ph-2.24+.20*s))@ry(4*sin(ph-1.35)))
    rotate('Hair.Root',world['Cranium']@rx((27 if run else 5.3)+(5 if run else 2.7)*sin(2*ph-1.49))@ry(3*sin(ph-.70)))
    rotate('Hair.End',world['Hair.Root']@rx((10 if run else 2.5)+(5.5 if run else 3.4)*sin(2*ph-2.56))@ry(4*sin(ph-1.62)))
    return hip
world={}
def bake():
    R.animation_data.action=None
    S.render.fps=60
    S.frame_start=0
    if not R.get('campus_gait'):
        for act in bpy.data.actions:
            if act.name in ('Walk','Run'):continue
            for layer in act.layers:
                for strip in layer.strips:
                    for bag in strip.channelbags:
                        for fc in bag.fcurves:
                            for p in fc.keyframe_points:
                                p.co.x*=2
                                p.handle_left.x*=2
                                p.handle_right.x*=2
                            fc.update()
    R['campus_gait']=1
    for name,last in [('Walk',FRAMES[0]),('Run',FRAMES[1])]:
        old=bpy.data.actions.get(name)
        if old:bpy.data.actions.remove(old)
        for p in B:p.matrix_basis.identity()
        for p in B:
            p.location=(0,0,0)
            p.rotation_quaternion=Q0
            p.scale=(1,1,1)
        act=bpy.data.actions.new(name)
        act.use_fake_user=True
        R.animation_data.action=act
        heights=[]
        for frame in range(last+1):
            heights.append(pose(frame/last,name=='Run'))
            for p in B:
                p.keyframe_insert('rotation_quaternion',frame=frame,group=p.name)
            B['Pelvis'].keyframe_insert('location',frame=frame,group='Pelvis')
        print(name,last,'height range',min(heights),max(heights),'cm per key',[(round((x-heights[i])*100,2)) for i,x in enumerate(heights[1:last//2+1])])
    S.frame_end=FRAMES[1]-1
    S.frame_set(0)
    print([(a.name,tuple(a.frame_range)) for a in bpy.data.actions])
bake()
