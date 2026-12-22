import sys, bpy, os
sys.argv=['x','--','16']
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'scene.py')).read())
sc.render.resolution_x=1280; sc.render.resolution_y=720
os.makedirs('/tmp/b3d/full',exist_ok=True)
for f in range(sc.frame_start, sc.frame_end+1):
    p=f'/tmp/b3d/full/r{f:04d}.png'
    if os.path.exists(p): continue
    sc.frame_set(f); sc.render.filepath=p; bpy.ops.render.render(write_still=True)
