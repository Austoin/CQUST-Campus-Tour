shader_type spatial;
render_mode unshaded,cull_front,shadows_disabled,fog_disabled;
void vertex(){ VERTEX+=NORMAL*0.00105; }
void fragment(){ ALBEDO=vec3(.28,.109,.16); }
