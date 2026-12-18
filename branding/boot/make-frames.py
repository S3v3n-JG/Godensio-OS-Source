#!/usr/bin/env python3
"""Writes the SVG sources of the Godensio OS start-up screen, in the landing page's receiver look:
the Godensio OS icon building itself (48 frames), and a receiver panel whose dial needle sweeps as the system starts.
The build turns them into PNG with rsvg-convert (hook 0045)."""
import os, sys
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'frames')
os.makedirs(out, exist_ok=True)
def w(name, s): open(os.path.join(out, name), 'w').write(s)
def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):  # ease out with a small overshoot
    x = clamp(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

OS_BG = '#2E1F55'
import math
ARC = 23 * math.radians(360 - math.degrees(math.atan2(18.12, 14.16)))  # real length of the G's curve (renderers ignore pathLength)
# ---------- the Godensio OS icon, as on the landing page's Godensio OS card ----------
N = 48
for i in range(N):
    t = 2.6 * i / (N - 1)
    tile = ease(t / .45); arc = ease((t - .25) / 1.0)
    ticks = [clamp((t - (1.05 + .12 * j)) / .3) for j in range(3)]
    stem = ease((t - 1.2) / .35); scr = back((t - 1.45) / .5); bar = clamp((t - 1.85) / .3)
    dot = clamp((t - .6) / .4); dot_s = 1.4 * dot if dot < .6 else 1.4 - .4 * ((dot - .6) / .4)
    glow = max(0.0, 1 - abs(t - 2.35) / .35)
    s = .86 + .14 * tile
    w(f'logo-{i}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="-8 -8 80 80">
<defs><filter id="g" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{3 + 3 * glow:.2f}"/></filter></defs>
<rect x="2" y="6" width="60" height="60" rx="14" fill="#3D2616" opacity="{.35 * tile:.3f}" filter="url(#g)"/>
<rect width="64" height="64" rx="14" fill="#F0A53A" opacity="{.5 * glow:.3f}" filter="url(#g)"/>
<g opacity="{tile:.3f}" transform="translate(32 32) scale({s:.3f}) translate(-32 -32)">
<rect width="64" height="64" rx="14" fill="{OS_BG}"/>
<path d="M46.16 13.88 A23 23 0 1 0 55 32" stroke-dasharray="{ARC:.2f} {ARC:.2f}" stroke-dashoffset="{ARC * (1 - arc):.2f}" fill="none" stroke="#EBE6DB" stroke-width="5.5" stroke-linecap="round"/>
<g stroke="#F0A53A" stroke-width="2.2" stroke-linecap="round">
<line x1="46.94" y1="19.01" x2="51.77" y2="14.81" opacity="{ticks[0]:.3f}"/>
<line x1="49.15" y1="22.1" x2="54.69" y2="18.9" opacity="{ticks[1]:.3f}"/>
<line x1="50.72" y1="25.55" x2="56.77" y2="23.47" opacity="{ticks[2]:.3f}"/></g>
<line x1="32" y1="32" x2="{32 + 6 * stem:.2f}" y2="32" stroke="#F0A53A" stroke-width="5.5" stroke-linecap="round" opacity="{min(1, stem * 3):.3f}"/>
<g opacity="{clamp(scr * 2):.3f}" transform="translate(48 30.5) scale({max(scr, 0.001):.3f}) translate(-48 -30.5)">
<rect x="39.5" y="24.5" width="17" height="12" rx="2" fill="#F0A53A"/>
<rect x="41.5" y="26.5" width="6" height="3.6" rx=".8" fill="{OS_BG}"/><rect x="48.5" y="26.5" width="6" height="3.6" rx=".8" fill="{OS_BG}"/>
<rect x="41.5" y="31" width="13" height="3.6" rx=".8" fill="{OS_BG}"/></g>
<path d="M44 39.5h{8 * bar:.2f}" stroke="#F0A53A" stroke-width="2" stroke-linecap="round" opacity="{1 if bar > 0 else 0}"/>
<circle cx="32" cy="32" r="{4.2 * dot_s:.2f}" fill="#EBE6DB"/>
</g></svg>''')

# ---------- full-screen brushed aluminium ----------
w('bg.svg', '''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080">
<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EBE8E1"/><stop offset=".4" stop-color="#E3E0D8"/><stop offset="1" stop-color="#D6D2C9"/></linearGradient>
<pattern id="h" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" fill-opacity=".18"/></pattern></defs>
<rect width="1920" height="1080" fill="url(#a)"/><rect width="1920" height="1080" fill="url(#h)"/></svg>''')

# ---------- the receiver panel: walnut cabinet, aluminium face, screws, name plate, dial window with printed scale ----------
PW, PH = 900, 288          # face plate
DX, DY, DW, DH = 24, 54, PW - 48, 210   # dial window inside the plate
ticks = ''.join(f'<rect x="{x * 5.5:.1f}" y="16" width="1" height="13" fill="#F3E9D2" fill-opacity=".35"/>' for x in range(int(DW / 5.5) + 1))
ticks += ''.join(f'<rect x="{11 + x * 22}" y="16" width="1.5" height="32" fill="#F3E9D2" fill-opacity=".75"/>' for x in range(int(DW / 22)))
nums = [88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108]
numt = ''.join(f'<text x="{(i + .5) * DW / len(nums):.0f}" y="70" text-anchor="middle" font-family="Archivo" font-weight="600" font-stretch="112%" font-size="13" fill="#F3E9D2" fill-opacity=".55">{n}</text>' for i, n in enumerate(nums))
w('panel.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="{PW + 24}" height="{PH + 24}">
<defs>
<linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9E6DF"/><stop offset="1" stop-color="#CFCBC2"/></linearGradient>
<pattern id="v" width="3" height="4" patternUnits="userSpaceOnUse"><rect width="1" height="4" fill="#fff" fill-opacity=".22"/><rect x="2" width="1" height="4" fill="#000" fill-opacity=".03"/></pattern>
<radialGradient id="glass" cx="50%" cy="120%" r="120%"><stop offset="0" stop-color="#4A2C10"/><stop offset=".45" stop-color="#2A1A0C"/><stop offset=".75" stop-color="#1D150D"/></radialGradient>
<linearGradient id="hi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset=".38" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="amb" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="#F0A53A" stop-opacity=".16"/><stop offset="1" stop-color="#F0A53A" stop-opacity="0"/></radialGradient>
<radialGradient id="screw" cx="35%" cy="35%" r="65%"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#9C978D"/><stop offset="1" stop-color="#6E695F"/></radialGradient>
<filter id="lampglow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<rect x="0" y="0" width="{PW + 24}" height="{PH + 24}" rx="33" fill="#3D2616"/>
<rect x="1" y="1" width="{PW + 22}" height="{PH + 22}" rx="32" fill="#5B3A22"/>
<g transform="translate(12 12)">
<rect width="{PW}" height="{PH}" rx="22" fill="url(#face)"/><rect width="{PW}" height="{PH}" rx="22" fill="url(#v)"/>
<rect x="10" y="0.5" width="{PW - 20}" height="1" fill="#fff"/>
<circle cx="17.5" cy="17.5" r="5.5" fill="url(#screw)"/><circle cx="{PW - 17.5}" cy="17.5" r="5.5" fill="url(#screw)"/>
<text x="34" y="36" font-family="Archivo" font-weight="700" font-stretch="112%" font-size="15" fill="#6B6357">Godensio OS</text>
<circle cx="{PW - 98}" cy="31" r="9" fill="#F0A53A" fill-opacity=".55" filter="url(#lampglow)"/><circle cx="{PW - 98}" cy="31" r="5" fill="#F0A53A"/>
<text x="{PW - 86}" y="36" font-family="Archivo" font-weight="600" font-size="15" fill="#6B6357">Starting</text>
<g transform="translate({DX} {DY})">
<rect width="{DW}" height="{DH}" rx="14" fill="url(#glass)"/>
{ticks}{numt}
<text x="{DW / 2}" y="140" text-anchor="middle" font-family="Archivo" font-weight="650" font-stretch="112%" font-size="30" fill="#F0A53A" fill-opacity=".45" filter="url(#lampglow)">Godensio OS</text>
<text x="{DW / 2}" y="140" text-anchor="middle" font-family="Archivo" font-weight="650" font-stretch="112%" font-size="30" fill="#FFF6E3">Godensio OS</text>
<text x="{DW / 2}" y="168" text-anchor="middle" font-family="Archivo" font-weight="500" font-size="15" fill="#FFE2B4" fill-opacity=".8">Tuning in</text>
<rect width="{DW}" height="{DH}" rx="14" fill="url(#hi)"/><rect width="{DW}" height="{DH}" rx="14" fill="url(#amb)"/>
<rect x=".5" y=".5" width="{DW - 1}" height="{DH - 1}" rx="13.5" fill="none" stroke="#FFDCA0" stroke-opacity=".08"/>
</g></g></svg>''')
# needle with its red glow; the script places it across the dial window as the system starts
w('needle.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="24" height="{DH - 16}">
<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E23B21" stop-opacity="0"/><stop offset=".08" stop-color="#E23B21"/><stop offset=".92" stop-color="#E23B21"/><stop offset="1" stop-color="#E23B21" stop-opacity="0"/></linearGradient>
<filter id="b" x="-100%" y="-10%" width="300%" height="120%"><feGaussianBlur stdDeviation="4"/></filter></defs>
<rect x="9" y="0" width="6" height="{DH - 16}" fill="url(#n)" opacity=".7" filter="url(#b)"/><rect x="10.5" y="0" width="3" height="{DH - 16}" fill="url(#n)"/></svg>''')
# geometry for the script
w('geometry.txt', f'PW={PW + 24} PH={PH + 24} DX={12 + DX} DY={12 + DY} DW={DW} DH={DH}\n')
print('frames written to', out)
