shader_type spatial;
render_mode unshaded, cull_disabled;
uniform vec2 focus;
uniform float span;
uniform int count;
uniform vec4 rects[48];
uniform vec4 frame[48];
varying vec2 ground;
void vertex(){
    ground=(MODEL_MATRIX*vec4(VERTEX,1.)).xz;
}
float outside(vec2 p, vec2 half_size) {
    return length(max(abs(p)-half_size,vec2(0.)));
}
void fragment() {
    float r=length((ground-focus)/max(span,5.));
    vec3 bg=vec3(.87,.898,.902);
    vec3 c=mix(vec3(.731,.775,.784),bg,smoothstep(.29,1.3,r));
    if (r<1.3){
        vec2 line=abs(fract(ground*.1+.5)-.5);
        vec2 width=max(fwidth(ground)*.10,vec2(.001));
        vec2 borders=1.-smoothstep(vec2(.0),width*1.22,line);
        c+=max(borders.x,borders.y)*.05*(1.-smoothstep(.30,1.07,r));
        float shadow=0.;
        for (int i=0;i<48;i++){
            if(i>=count)break;
            vec4 b=rects[i];
            vec4 f=frame[i];
            vec2 p=ground-b.xy;
            mat2 rot=mat2(vec2(f.x,-f.y),vec2(f.y,f.x));
            vec2 d=rot*p;
            float a=outside(d,b.zw);
            float proj=outside(d-rot*vec2(.262,-.195)*f.z,b.zw);
            shadow=max(shadow,.31*exp(-a*.49)+.18*exp(-proj*.276));
        }
        c*=1.-shadow;
    }
    ALBEDO=OUTPUT_IS_SRGB ? c : pow(c,vec3(2.2));
}
