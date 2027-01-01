shader_type sky;
float hash(vec2 p){
    vec3 p3=fract(p.xyx*vec3(.1031,.11369,.13787)); p3+=dot(p3,p3.yzx+19.19); return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){
    vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1)),f.x),f.y);
}
void sky(){
    vec3 v=EYEDIR;
    float h=max(v.y,0.);
    vec3 col=mix(vec3(.993,.921,.815),vec3(.534,.804,.94),smoothstep(-.05,.18,h));
    col=mix(col,vec3(.251,.601,.884),smoothstep(.12,.77,h));
    vec2 uv=(v.xz+vec2(.07,.0))/max(.055,h)*1.12;
    float f=.55*noise(uv)+.25*noise(2.3*uv)+.13*noise(5.1*uv)+.07*noise(10.9*uv);
    float cloud=smoothstep(.51,.66,f)*smoothstep(.055,.23,h);
    col=mix(col,vec3(.996,.98,.942),cloud*.86);
    float sun=clamp(dot(v,normalize(vec3(-.65,.49,.73))),0.,1.);
    col+=vec3(.35,.205,.094)*pow(sun,18.);
    COLOR=mix(col,vec3(1.,1.,.96),smoothstep(.9985,.9993,sun));
}
