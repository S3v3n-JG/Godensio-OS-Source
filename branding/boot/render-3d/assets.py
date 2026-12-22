# Medallion stills for icons, the sign-in screen and the app loader: face-on, transparent background
import sys, bpy, math
sys.argv=['x','--','64']
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'scene.py')).read())
for o in list(bpy.data.objects):
    if o.animation_data: o.animation_data_clear()
for d in list(bpy.data.curves)+list(bpy.data.lights)+list(bpy.data.cameras):
    if d.animation_data: d.animation_data_clear()
for m in bpy.data.materials:
    if m.node_tree and m.node_tree.animation_data: m.node_tree.animation_data_clear()
for t,m,loc,rot in ticks:
    t.location=loc; t.rotation_euler=rot; m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
root.rotation_euler=(math.radians(90),0,0); root.location=(0,0,0)
cu.bevel_factor_end=1; strip.location=(-6,-3,0); txt.hide_render=True
cam.location=(0,-6,0); tgt.location=(0,0,0); cd.lens=50; cd.dof.use_dof=False
cd.type='ORTHO'; cd.ortho_scale=2.12
sc.render.film_transparent=True; sc.render.resolution_x=1024; sc.render.resolution_y=1024
sc.view_settings.look='AgX - Punchy'
area('front',(0,-5,2.5),(math.radians(62),0,0),4,500,(1,0.92,0.8))
# with needle at its logo angle (up and to the right)
pivot.rotation_euler=(0,0,math.radians(31)); pivot.scale=(1,1,1); hub.scale=(1,1,1)
sc.render.filepath='/tmp/b3d/assets/medallion.png'; bpy.ops.render.render(write_still=True)
# face only (the sign-in and the loader draw their own moving needle)
nd.hide_render=True; hub.hide_render=True
sc.render.filepath='/tmp/b3d/assets/medallion-face.png'; bpy.ops.render.render(write_still=True)
