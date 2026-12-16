#!/usr/bin/env python3
"""Writes the 48 SVG frames of the Godensio start-up animation (the landing-page logo building itself).
The build turns them into PNG with rsvg-convert (hook 0050)."""
import math, os, sys
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'frames')
os.makedirs(out, exist_ok=True)
def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def needle_angle(t):  # seconds 1.0..2.5: sweep from -300deg, overshoot, settle
    k = clamp((t - 1.0) / 1.5)
    if k < .2: return -300 + 60 * (k / .2)
    if k < .7: return -240 + 254 * ease((k - .2) / .5)
    if k < .85: return 14 - 20 * ((k - .7) / .15)
    return -6 + 6 * ((k - .85) / .15)
N = 48
for i in range(N):
    t = 2.9 * i / (N - 1)
    tile = ease(t / .5); arc = ease((t - .3) / 1.1); dot = clamp((t - .7) / .5)
    dot_s = 1.5 * dot if dot < .6 else 1.5 - .5 * ((dot - .6) / .4)
    ticks = [clamp((t - (1.3 + .12 * j)) / .35) for j in range(3)]
    ang = needle_angle(t); nscale = clamp((t - 1.0) / .3)
    glow = max(0.0, 1 - abs(t - 2.7) / .4)
    s = .86 + .14 * tile
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="-8 -8 80 80">
<defs><filter id="g" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{3 + 3 * glow:.2f}"/></filter></defs>
<rect x="2" y="6" width="60" height="60" rx="14" fill="#2E1F55" opacity="{.25 * tile:.3f}" filter="url(#g)"/>
<rect x="0" y="0" width="64" height="64" rx="14" fill="#F0A53A" opacity="{.55 * glow:.3f}" filter="url(#g)"/>
<g opacity="{tile:.3f}" transform="translate(32 32) scale({s:.3f}) translate(-32 -32)">
<rect width="64" height="64" rx="14" fill="#14161B"/>
<path d="M46.16 13.88 A23 23 0 1 0 55 32" pathLength="100" stroke-dasharray="100" stroke-dashoffset="{100 * (1 - arc):.2f}" fill="none" stroke="#EBE6DB" stroke-width="5.5" stroke-linecap="round"/>
<g stroke="#F0A53A" stroke-width="2.2" stroke-linecap="round">
<line x1="46.94" y1="19.01" x2="51.77" y2="14.81" opacity="{ticks[0]:.3f}"/>
<line x1="49.15" y1="22.1" x2="54.69" y2="18.9" opacity="{ticks[1]:.3f}"/>
<line x1="50.72" y1="25.55" x2="56.77" y2="23.47" opacity="{ticks[2]:.3f}"/></g>
<g transform="rotate({ang:.2f} 32 32) translate(32 32) scale({nscale:.3f} 1) translate(-32 -32)"><line x1="32" y1="32" x2="54.5" y2="32" stroke="#F0A53A" stroke-width="5.5" stroke-linecap="round"/></g>
<circle cx="32" cy="32" r="{4.2 * dot_s:.2f}" fill="#EBE6DB"/>
</g></svg>'''
    open(os.path.join(out, f'logo-{i}.svg'), 'w').write(svg)
open(os.path.join(out, 'wordmark.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="420" height="80"><text x="210" y="60" text-anchor="middle" font-family="Archivo" font-weight="800" font-stretch="125%" font-size="60" letter-spacing="1.2" fill="#2B2620">Godensio</text></svg>')
open(os.path.join(out, 'track.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="340" height="14"><defs><radialGradient id="d" cx="50%" cy="120%" r="120%"><stop offset="0" stop-color="#4A2C10"/><stop offset=".75" stop-color="#1D150D"/></radialGradient></defs><rect width="340" height="14" rx="7" fill="url(#d)"/></svg>')
open(os.path.join(out, 'fill.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="334" height="8"><defs><linearGradient id="f"><stop offset="0" stop-color="#FFD38C"/><stop offset="1" stop-color="#F0A53A"/></linearGradient></defs><rect width="334" height="8" rx="4" fill="url(#f)"/><rect x="331" width="3" height="8" fill="#E23B21"/></svg>')
print('frames written to', out)
