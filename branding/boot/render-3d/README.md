# Godensio OS start-up, in 3D

The start-up animation and the medallion pictures are rendered ahead of time with Blender's Python module (`pip install bpy`).

1. `python3 render_all.py` renders the 6-second animation (30 frames a second) into `/tmp/b3d/full`.
2. `python3 post2.py /tmp/b3d/full /tmp/b3d/post` adds the glow, the soft edges and the gold dust.
3. The start-up screen uses 20 frames a second at 960x540: `intro-N.png` (0 to 3.4 s, plays once) and `loop-N.png` (3.4 to 5.8 s, the needle turning, repeats until the computer is ready).
4. `python3 assets.py` renders the medallion face-on with a clear background: the icon in every size, the sign-in screen and the app loader use it.
