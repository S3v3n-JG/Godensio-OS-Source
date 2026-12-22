import bpy, math, random, sys, mathutils
from mathutils import Vector
FPS=30
def F(t): return 1+round(t*FPS)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=F(6.0)
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 48
sc.cycles.use_denoising=True; sc.render.resolution_x=1920; sc.render.resolution_y=1080
sc.render.film_transparent=False; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'
sc.cycles.max_bounces=4; sc.cycles.glossy_bounces=3; sc.cycles.diffuse_bounces=1; sc.cycles.transparent_max_bounces=2
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.03,0.02,0.012,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
def mat(name,col,metal,rough,em=None,es=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    return m
GOLD=mat('gold',(1.0,0.66,0.26),1,0.18); CHROME=mat('chrome',(1.0,0.95,0.86),1,0.16)
ENAMEL=mat('enamel',(0.004,0.003,0.002),0,0.12); RED=mat('red',(0.85,0.08,0.03),0.2,0.25,(1,0.15,0.05),0.6)
FLOOR=mat('floor',(0.01,0.008,0.006),0,0.12)
root=bpy.data.objects.new('coin',None); sc.collection.objects.link(root); root.rotation_euler=(math.radians(90),0,0)
def link(o,parent=root): o.parent=parent; return o
# rim: annulus via boolean
bpy.ops.mesh.primitive_cylinder_add(vertices=160,radius=1.0,depth=0.16,location=(0,0,0)); rim=bpy.context.object; rim.data.materials.append(GOLD)
bpy.ops.mesh.primitive_cylinder_add(vertices=160,radius=0.852,depth=0.4,location=(0,0,0)); cut=bpy.context.object
bo=rim.modifiers.new('b','BOOLEAN'); bo.object=cut; bo.operation='DIFFERENCE'; bpy.context.view_layer.objects.active=rim; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(cut)
bv=rim.modifiers.new('bv','BEVEL'); bv.width=0.025; bv.segments=4; bv.limit_method='ANGLE'
bpy.ops.object.shade_smooth(); link(rim)
bpy.ops.mesh.primitive_cylinder_add(vertices=160,radius=0.86,depth=0.1,location=(0,0,-0.01)); en=bpy.context.object; en.data.materials.append(ENAMEL); link(en)
# ticks on the rim face
ticks=[]
for i in range(36):
    a=math.radians(90-i*10); L=0.075 if i%3 else 0.105; r0=0.872
    bpy.ops.mesh.primitive_cube_add(size=1); t=bpy.context.object
    t.scale=(L,0.022,0.03); t.rotation_euler=(0,0,a); r=r0+L/2
    t.location=(r*math.cos(a),r*math.sin(a),0.085)
    m=mat(f't{i}',(0.02,0.015,0.01),0.3,0.3,(1.0,0.55,0.12),0); t.data.materials.append(m)
    link(t); ticks.append((t,m,t.location.copy(),t.rotation_euler.copy()))
# chrome G as curve with bevel
cu=bpy.data.curves.new('G','CURVE'); cu.dimensions='3D'; cu.bevel_depth=0.082; cu.bevel_resolution=6; cu.use_fill_caps=True
sp=cu.splines.new('POLY'); pts=[]
r=0.59; a0=54; 
for k in range(0,91):
    a=math.radians(a0+(360-a0)*k/90); pts.append((r*math.cos(a),r*math.sin(a),0.1))
pts.append((0.295,0,0.1))
sp.points.add(len(pts)-1)
for p,(x,y,z) in zip(sp.points,pts): p.co=(x,y,z,1)
G=bpy.data.objects.new('G',cu); sc.collection.objects.link(G); G.data.materials.append(CHROME); link(G)
# needle + hub
pivot=bpy.data.objects.new('pivot',None); sc.collection.objects.link(pivot); link(pivot); pivot.location=(0,0,0.2)
bpy.ops.mesh.primitive_cube_add(size=1); nd=bpy.context.object; nd.scale=(0.5,0.034,0.025); nd.location=(0.25,0,0); nd.data.materials.append(RED); link(nd,pivot)
bv=nd.modifiers.new('bv','BEVEL'); bv.width=0.01; bv.segments=3
bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=0.085,depth=0.06,location=(0,0,0.22)); hub=bpy.context.object; hub.data.materials.append(GOLD); link(hub)
bv=hub.modifiers.new('bv','BEVEL'); bv.width=0.015; bv.segments=3; bpy.ops.object.shade_smooth()
# text
tc=bpy.data.curves.new('txt','FONT'); tc.body='GODENSIO OS'
try: tc.font=bpy.data.fonts.load('/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf')
except Exception as e: print(e)
tc.align_x='CENTER'; tc.size=0.36; tc.extrude=0.05; tc.bevel_depth=0.012; tc.bevel_resolution=3; tc.space_character=1.12
txt=bpy.data.objects.new('txt',tc); sc.collection.objects.link(txt); txt.data.materials.append(CHROME); txt.rotation_euler=(math.radians(90),0,0)
# floor

# lights
def area(name,loc,rot,size,power,col,shape='RECTANGLE',sy=None):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power; l.color=col; l.shape=shape; l.size=size
    if sy: l.size_y=sy
    o=bpy.data.objects.new(name,l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
key=area('key',(-3.5,-4,3.5),(math.radians(55),0,math.radians(-40)),3,900,(1,0.9,0.78))
rimL=area('rimL',(3.5,3,2.5),(math.radians(-60),0,math.radians(140)),2,700,(1,0.55,0.2))
strip=area('strip',(-6,-3,0),(math.radians(90),0,0),0.25,320,(1,0.95,0.85),'RECTANGLE',5)
fill=area('fill',(0,-6,-1),(math.radians(100),0,0),6,90,(1,0.8,0.6))
# reflection cards: seen in the metal, not by the camera
def card(loc,rot,sx,sy,strength,col):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=rot); p=bpy.context.object; p.scale=(sx,sy,1)
    m=bpy.data.materials.new('card'); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=strength
    nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0]); p.data.materials.append(m)
    p.visible_camera=False; p.visible_shadow=False; return p
card((0,-5,3.2),(math.radians(-60),0,0),9,1.2,3,(1,0.92,0.8))
card((-4,-3,0.3),(0,math.radians(-75),0),0.6,6,4,(1,0.85,0.65))
card((4,-2,-0.6),(0,math.radians(75),0),0.5,5,3,(1,0.55,0.2))
card((0,-4,-2.4),(math.radians(70),0,0),8,0.8,1.5,(0.9,0.5,0.2))
# camera
cd=bpy.data.cameras.new('cam'); cd.lens=50; cd.dof.use_dof=True; cd.dof.aperture_fstop=2.2
cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam
tgt=bpy.data.objects.new('tgt',None); sc.collection.objects.link(tgt); cd.dof.focus_object=tgt
tr=cam.constraints.new('TRACK_TO'); tr.target=tgt; tr.track_axis='TRACK_NEGATIVE_Z'; tr.up_axis='UP_Y'
# ---- animation helpers
def key(obj,path,t,val,interp='BEZIER',idx=-1):
    sc.frame_set(F(t))
    if isinstance(val,(tuple,list,Vector,mathutils.Euler)):
        setattr(obj,path,val)
    else:
        if idx>=0:
            v=list(getattr(obj,path)); v[idx]=val; setattr(obj,path,v)
        else: setattr(obj,path,val)
    obj.keyframe_insert(path,index=idx,frame=F(t))
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def inout(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x,o=1.8): x=max(0,min(1,x)); return 1+(o+1)*(x-1)**3+o*(x-1)**2
def every(fn,t0,t1):
    for f in range(F(t0),F(t1)+1): fn((f-1)/FPS)
random.seed(4)
# coin spin and rise (0 - 1.7)
def coin_at(t):
    p=inout(t/1.7); root.rotation_euler=(math.radians(90),0,math.radians(-720*(1-p))); root.location=(0,0,-2.2*(1-ease(t/1.1)))
    root.keyframe_insert('rotation_euler',frame=F(t)); root.keyframe_insert('location',frame=F(t))
every(coin_at,0,1.8)
# ticks fly in (0.2 - 1.6) with glow trail
for i,(t,m,loc,rot) in enumerate(ticks):
    t0=0.15+i*0.03; t1=t0+0.55
    far=Vector((random.uniform(-6,6),random.uniform(-4,4),random.uniform(2,8)))
    spin=random.uniform(-6,6)
    def tk(tt,t=t,m=m,loc=loc,rot=rot,far=far,t0=t0,t1=t1,spin=spin):
        p=ease((tt-t0)/(t1-t0))
        t.location=far.lerp(loc,p); t.rotation_euler=(rot[0]+spin*(1-p),rot[1]+spin*(1-p),rot[2])
        t.scale=(t.scale[0],t.scale[1],t.scale[2])
        t.keyframe_insert('location',frame=F(tt)); t.keyframe_insert('rotation_euler',frame=F(tt))
        b=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        flash=max(0,1-abs(tt-t1)/0.25)
        lit=0
        if tt>3.4: lit=6 if i < int(36*min(1,(tt-3.4)/2.4))+1 else 0
        b.default_value=(4 if tt<t1 else 0)+12*flash+lit; b.keyframe_insert('default_value',frame=F(tt))
    every(tk,0,6.0)
# G writes itself (1.2 - 2.0)
def gw(tt):
    cu.bevel_factor_end=max(0.001,ease((tt-1.2)/0.8)); cu.keyframe_insert('bevel_factor_end',frame=F(tt))
every(gw,0,2.1)
# needle swing (1.9 - 2.6) then loading rotation (3.4 - )
def ns(tt):
    if tt<1.9: a=-215; s=0.0
    elif tt<3.4: a=-215+(90+215)*back((tt-1.9)/0.7); s=min(1,(tt-1.9)/0.15)
    else: a=90-360*inout(min(1,(tt-3.4)/2.4)); s=1
    pivot.rotation_euler=(0,0,math.radians(a)); pivot.scale=(s,s,s)
    pivot.keyframe_insert('rotation_euler',frame=F(tt)); pivot.keyframe_insert('scale',frame=F(tt))
    h=0 if tt<1.9 else back((tt-1.9)/0.3,2.5); hub.scale=(h,h,h); hub.keyframe_insert('scale',frame=F(tt))
every(ns,0,6.0)
# light sweep (2.2 - 3.0)
def sw(tt):
    strip.location=(-6+12*inout((tt-2.2)/0.8),-3,0); strip.keyframe_insert('location',frame=F(tt))
every(sw,0,3.1)
# text rises (2.7 - 3.5)
def tx(tt):
    p=ease((tt-2.5)/0.8); txt.location=(0,0.15,-1.85+0.45*p) ; txt.scale=(1,1,1)
    txt.keyframe_insert('location',frame=F(tt))
every(tx,0,3.6)
# camera: starts close/side, orbits to front, pulls back
def cm(tt):
    p=inout(tt/2.6); q=inout((tt-2.4)/1.4)
    ang=math.radians(-55*(1-p)); dist=3.2+2.8*p+1.0*q; h=0.9*(1-p)+0.1*q
    cam.location=(dist*math.sin(ang),-dist*math.cos(ang),h); tgt.location=(0,0,-0.42*q)
    cam.keyframe_insert('location',frame=F(tt)); tgt.keyframe_insert('location',frame=F(tt))
every(cm,0,6.0)
