shader_type spatial;
render_mode unshaded,cull_disabled,fog_disabled;
uniform int part=0;
void fragment(){
    vec3 c=COLOR.rgb;
    if (OUTPUT_IS_SRGB) {
        c=mix(12.92*c,1.055*pow(max(c,vec3(0.0)),vec3(1.0/2.4))-0.055,step(0.0031308,c));
    }
    vec3 n=normalize((INV_VIEW_MATRIX*vec4(NORMAL,0.)).xyz);
    vec3 key=normalize(vec3(-.56,.82,.42));
    float nl=dot(n,key);
    float edge=pow(1.-clamp(abs(dot(NORMAL,VIEW)),0.,1.),3.);
    float line=smoothstep(-.27,.22,nl);
    float fill=smoothstep(.25,.95,nl);
    vec3 shade=mix(vec3(.82,.77,.86),vec3(.977,.97,.983),line)+vec3(.044,.037,.023)*fill;
    if(part==2){
        // Always leave the painted features on a broad, even field of light.
        c*=mix(vec3(.945,.891,.92),vec3(1.01,1.,.993),smoothstep(-.4,.60,nl));
    }else if(part==3){
        vec3 world_v=normalize((INV_VIEW_MATRIX*vec4(VIEW,0.)).xyz);
        float gleam=dot(n,normalize(key*.84+world_v));
        c*=mix(shade,vec3(.992,.99,.972),.35);
        c+=vec3(.076,.062,.047)*smoothstep(.89,.987,gleam)*smoothstep(.02,.48,n.y);
        c+=vec3(.103,.099,.083)*edge*smoothstep(-.28,.54,n.y);
    }else if(part!=1){
        float cell=smoothstep(-.10,-.014,nl);
        c*=mix(shade,mix(vec3(.80,.704,.825),vec3(1.015,.998,.993),cell),part==4?.45:.28);
        c+=vec3(.111,.083,.064)*edge*smoothstep(-.18,.66,n.y);
    }
    ALBEDO=c;
}
