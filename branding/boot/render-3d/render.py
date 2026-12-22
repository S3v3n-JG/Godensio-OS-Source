import sys, bpy
args=sys.argv[sys.argv.index('--')+1:]
samples=args[0]; out=args[1]; RW=int(args[2]); times=[float(x) for x in args[3:]]
sys.argv=['x','--',samples]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'scene.py')).read())
sc.render.resolution_x=RW; sc.render.resolution_y=RW*9//16
for t in times:
    sc.frame_set(F(t)); sc.render.filepath=f'{out}/s{t:.2f}.png'; bpy.ops.render.render(write_still=True)
