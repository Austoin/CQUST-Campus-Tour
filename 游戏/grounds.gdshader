shader_type spatial;
render_mode cull_disabled,diffuse_lambert,specular_disabled;
uniform int region=0;
uniform bool aerial=false;
uniform sampler2D site_ao : filter_linear_mipmap, repeat_disable;
uniform vec2 feet;
varying vec3 pos;
void vertex(){
    pos=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
    if(region==3){
        float gust=sin(TIME*1.72+pos.x*.34+pos.z*.65);
        VERTEX.x+=gust*smoothstep(1.8,6.2,pos.y)*.097;
        VERTEX.z+=smoothstep(2.,6.6,pos.y)*.044*sin(pos.z*1.2+TIME*2.11);
    }
}
float hash(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float noise(vec2 p){
    vec2 i=floor(p),f=smoothstep(vec2(0.),vec2(1.),fract(p));
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1)),f.x),f.y);
}
void fragment(){
    vec3 c=COLOR.rgb;
    if(OUTPUT_IS_SRGB){
        c=mix(12.92*c,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));
    }
    vec2 p=pos.xz;
    if(region==1){
        float r=noise(p*.46)*.52+noise(p*2.14)*.16+noise(p*.047)*.32;
        c*=vec3(.754,.79,.87)*(.66+.57*r);
        c+=vec3(.034,.028,.004)*smoothstep(.795,.86,noise(p*23.))*max(0.,1.-length(p-feet)/13.);
    }else if(region==2){
        vec2 uv=mat2(vec2(.788,-.616),vec2(.616,.788))*p;
        float near=1.-smoothstep(5.,23.,distance(p,feet));
        vec2 tile=uv*vec2(1.05,1.92);
        tile.x+=step(1.,mod(floor(tile.y),2.))*.5;
        vec2 q=abs(fract(tile+.5)-.5);
        float line=(1.-smoothstep(.002,.019,min(q.x,q.y)))*near;
        float paving=step(.11,c.r-c.b);
        c*=(.984+.033*noise(p*45.)+.012*noise(p*.42));
        c*=1.+paving*near*(hash(floor(tile))*.055-.027)-line*paving*.175;
    }else if(region==3){
        float h=smoothstep(2.2,6.55,pos.y);
        c*=vec3(.781,.853,.808)+.055*h;
        c=mix(c,vec3(dot(c,vec3(.21,.72,.07))),.109);
        if(!aerial && pos.y>2. && distance(p,feet)<44.){
            float speck=noise(vec2(pos.x+pos.y*.72,pos.z+.36*pos.y)*5.);
            float leaves=noise(vec2(pos.x*1.88+pos.z*.92,pos.y)*9.49);
            c*=.799+.213*leaves+.138*smoothstep(.66,.85,speck);
            c+=(speck-.5)*.123+.058*smoothstep(.67,.88,speck);
        }
    }else if(region==4 || region==12){
        float a=noise(p*vec2(1.11,3.50)+TIME*.78);
        float b=noise(p*vec2(.62,4.6)+vec2(TIME*.54,-TIME*.94));
        vec3 view=normalize((INV_VIEW_MATRIX*vec4(VIEW,0.)).xyz);
        float sky=pow(1.-clamp(view.y,0.,1.),3.5);
        float wave=a*.35+b*.65;
        vec3 bed=mix(vec3(.093,.419,.454),vec3(.276,.679,.631),noise(p*.072)*.56+.44*wave);
        float ink=noise(vec2(p.x*.18,p.y*.58)+.26*wave);
        vec3 reflection=mix(vec3(.201,.536,.528),vec3(.645,.848,.937),smoothstep(.12,.82,ink));
        c=mix(bed,reflection,.35+sky*.64);
        c+=.203*smoothstep(.73,.845,wave)*smoothstep(.12,.5,sky+.12);
        c+=.07*(a-.43);
        if(region==12){
            // Darker, greener reflecting pools. Broken virtual reflection of the window fins.
            vec2 local=mat2(vec2(.809017,-.587785),vec2(.587785,.809017))*(p+vec2(73.6,57.4));
            vec3 ray=normalize((INV_VIEW_MATRIX*vec4(-VIEW,0.)).xyz);
            vec2 dir=mat2(vec2(.809017,-.587785),vec2(.587785,.809017))*ray.xz;
            float dist=(local.y-11.)/max(-dir.y,.08);
            float hitx=local.x+dist*dir.x+(wave-.5)*.41;
            float h=dist*abs(ray.y)+.32*(wave-.5);
            float fins=smoothstep(.83,.985,abs(sin(hitx*6.16)));
            float ledge=smoothstep(.87,.967,cos((h-2.55)*2.04));
            vec3 facade=mix(vec3(.08,.20,.21),vec3(.46,.54,.44),max(fins,ledge));
            facade=mix(vec3(.086,.252,.149),facade,smoothstep(1.9,2.91,h));
            float visible=step(.18,-dir.y)*(1.-smoothstep(23.,26.,abs(hitx)))*(1.-smoothstep(22.,25.,h));
            c=mix(c*vec3(.65,.77,.57),facade,.70*visible);
        }
    }else if(region==0 && c.b-c.r>.074 && c.g>c.r){
        float floor_y=fract((pos.y-1.)/2.91);
        vec3 world_normal=(INV_VIEW_MATRIX*vec4(NORMAL,0.)).xyz;
        float side=dot(world_normal.xz,vec2(-.68,.21));
        float reflected=noise(p*.21+vec2(0.,floor_y*.87));
        c*=.88+.10*side+.13*reflected;
        c=mix(c,vec3(.73,.846,.86),.31*smoothstep(.0,.63,floor_y));
        c*=1.-.16*smoothstep(.41,.592,floor_y);
    }
    if(region==13){
        vec3 n=normalize((INV_VIEW_MATRIX*vec4(NORMAL,0.)).xyz);
        vec3 eye=normalize((INV_VIEW_MATRIX*vec4(VIEW,0.)).xyz);
        float near=1.0-smoothstep(40.,163.,length(p-CAMERA_POSITION_WORLD.xz));
        vec2 uv=vec2(dot(p,vec2(-n.z,n.x)),pos.y);
        if(c.b-c.r>.072 && c.g>c.r && abs(n.y)<.62){
            // Reflected sky, bands of environmental colour and subtle variation between individual panes.
            vec3 refl=reflect(-eye,n);
            float angle=pow(1.-abs(dot(eye,n)),3.);
            float canopy=noise(refl.xz*6.+p*.09)*.22;
            float horizon=smoothstep(-.185,.265,refl.y+.11-canopy);
            vec3 environment=mix(vec3(.163,.261,.245),vec3(.588,.772,.889),horizon);
            float cloud=noise(refl.xz*6.+refl.y*9.);
            c=mix(c,environment,.17+.24*angle+.139*horizon);
            c+=vec3(.081,.083,.078)*smoothstep(.48,.82,cloud)*horizon;
            c*=.913+.107*noise(uv*.56);
        }else{
            // Fine cast-concrete grain, stone courses and weathering at the base of piers.
            vec2 surface=abs(n.y)<.63 ? uv : p;
            float grain=noise(surface*27.)-.5;
            vec2 block=abs(fract(surface*vec2(.87,1.28))-.5);
            float joint=smoothstep(.484,.498,max(block.x,block.y));
            c*=.92+.053*noise(surface*.98)+near*(.049*grain-.065*joint);
            c*=1.-.147*(1.-smoothstep(.04,1.48,pos.y));
            if(min(c.r,min(c.b,c.g))>.946 && n.y<-.8)EMISSION=c*.27;
        }
    }
    if(region==7 || region==8 || region==9){
        vec3 n=normalize((INV_VIEW_MATRIX*vec4(NORMAL,0.)).xyz);
        vec2 room=mat2(vec2(.809017,-.587785),vec2(.587785,.809017))*(p+vec2(73.6,57.4));
        if(region==8){
            vec2 t=room*1.38;
            float v=mod(floor(t.x)+floor(t.y),2.);
            vec2 a=mix(t,t.yx,v);
            float weave=noise(a*vec2(57.,3.9))*.56+noise(a*vec2(94.,15.))*.44;
            vec2 b=abs(fract(t)-.5);
            float seam=smoothstep(.471,.50,max(b.x,b.y));
            c*=.882+.16*weave+.064*hash(floor(t))-.06*seam;
        }else if(region==9){
            c*=.92+.039*noise(room*4.);
            float scattered=length(mod(room+vec2(2.5,2.),vec2(5.,4.))-vec2(2.5,2.));
            c+=vec3(.096,.106,.12)*exp(-scattered*scattered*.45);
        }
        float h=mod(pos.y-2.55,3.08);
        float bounce=.91+.05*cos(room.x*2.1)*cos(room.y*1.69);
        if(region==7){
            vec2 v=abs(room);
            float skyglass=step(.65,c.r)*step(.064,c.b-c.r)*step(.71,c.g);
            c+=skyglass*(vec3(.15,.14,.12)*smoothstep(1.24,2.4,h)-vec3(.21,.132,.154)*(1.-smoothstep(.89,1.56,h+.13*noise(v*.81))));
            // Softer occlusion below each metal shelf, plus narrow highlights on book spines.
            if(v.x>5.3 && v.x<21.8 && room.y<5.26 && room.y> -7.7 && h<2.25){
                float slot=fract((h-.143)/.344);
                float sheen=pow(sin(room.y*83.)*.5+.5,5.);
                bounce*=.84+.19*smoothstep(.03,.31,slot)-.30*smoothstep(.62,.99,slot)+.029*sheen;
            }
            bounce+=.129*n.y+.066*dot(n.xz,vec2(-.91,.40));
            bounce*=.84+.16*smoothstep(.01,.53,h);
            if(min(min(c.r,c.g),c.b)>.94 && h>2.6)bounce=1.14;
        }
        c*=bounce;
    }
    if(region==10){
        float floor_y=fract((pos.y-2.55)/3.08);
        if(c.b>c.r){
            float wave=noise(p*.26+vec2(.28,floor_y*.74));
            c*=.80+.29*wave;
            c+=vec3(.057,.081,.105)*smoothstep(.13,.79,floor_y);
        }
    }
    if(region==11 && c.g>c.r*1.2)c*=.79+.33*noise(p*6.9);
    if(region==1 || region==2 || region==5 || region==8 || region==9 || region==11){
        vec2 shade=(p-feet)*vec2(2.8,3.1);
        c*=1.-.29*exp(-dot(shade,shade));
    }
    c*=region==2 ? vec3(.737,.761,.795) : (region==1 || region==5 || region==4 || region==12 ? vec3(.775,.806,.83) : vec3(.916,.927,.95));
    if(aerial){
        if(region==4)c=mix(vec3(.255,.635,.682),c,.25);
        if(region==1)c=mix(vec3(.42,.584,.335),c,.49);
        c*=mix(.985,.77,max(0.,(INV_VIEW_MATRIX*vec4(NORMAL,0.)).y));
    }
    ALBEDO=c;
    if(region==13){
        ALBEDO*=vec3(.887,.895,.898);
    }
    if(region==1 || region==2 || region==5 || region==11 || (region==0 && pos.y<.2)){
        vec2 site_uv=(p+vec2(525.,464.))/vec2(1330.,840.);
        vec3 shade=texture(site_ao,site_uv).rgb;
        float far=aerial ? 1. : smoothstep(29.,98.,distance(p,CAMERA_POSITION_WORLD.xz));
        float foliage=shade.b*(.69+.43*noise(p*3.4));
        float projection=max(foliage*.82,shade.g);
        float depth=1.-.237*shade.r-(.19+.172*far)*projection;
        ALBEDO*=mix(vec3(.95,.981,1.09),vec3(1.),depth)*max(.47,depth);
    }
    if(region==6){ALBEDO=vec3(0.); EMISSION=c*.86;}
    if(region==7 || region==8 || region==9){ALBEDO=vec3(0.);EMISSION=c*1.075;}
    ROUGHNESS=.96;
}
