shader_type spatial;
render_mode unshaded,cull_disabled,depth_prepass_alpha;
void fragment(){
    vec2 p=(UV-.5)*2.;
    p.x*=1.28-.35*p.y;
    float d=dot(p,p)+max(0.,.15-abs(p.x))*smoothstep(.48,.92,p.y)*2.9;
    if(d>.915)discard;
    ALBEDO=mix(vec3(.99,.53,.61),vec3(1.,.91,.84),UV.y);
    ALPHA=.87*smoothstep(.44,1.51,length(VERTEX));
}
