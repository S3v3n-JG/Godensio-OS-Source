#!/usr/bin/env python3
"""Writes the Godensio launcher themes as Godensio OS themes (Theme store = System Settings > Global Theme):
for each theme a colour scheme, a global theme package and a wallpaper with the Godensio watermark.
Godensio (Receiver) and Liquid glass already exist; this adds the other nine launcher themes."""
import os, json, sys
root = sys.argv[1]  # build/config/includes.chroot
import base64 as _b64, os as _os
MEDAL = "data:image/png;base64," + _b64.b64encode(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "medallion-512.png"), "rb").read()).decode()
LOGO = ('<path d="M46.16 13.88 A23 23 0 1 0 55 32" fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round"/>'
        '<g stroke="{a}" stroke-width="2.2" stroke-linecap="round"><line x1="46.94" y1="19.01" x2="51.77" y2="14.81"/>'
        '<line x1="49.15" y1="22.1" x2="54.69" y2="18.9"/><line x1="50.72" y1="25.55" x2="56.77" y2="23.47"/></g>'
        '<line x1="32" y1="32" x2="54.5" y2="32" stroke="{a}" stroke-width="5.5" stroke-linecap="round"/><circle cx="32" cy="32" r="4.2" fill="{c}"/>')
# id, name, description, dark?, window bg, view bg, text, inactive text, accent, accent 2, wallpaper top, wallpaper bottom, pattern
T = [
 ("neoncity", "Neon City", "The original Godensio Desk look: city lights, magenta and cyan on deep night", True,
  "#161033", "#0F0B26", "#EDE7FF", "#9C93C9", "#FF2BD6", "#18E0FF", "#0B0820", "#2A0E4A", "grid"),
 ("metro", "Metro", "Flat, bold and square, like the first live tiles", True,
  "#1F1F1F", "#2B2B2B", "#FFFFFF", "#A6A6A6", "#0078D7", "#00B294", "#1D1D1D", "#1D1D1D", "tiles"),
 ("aero", "Aero", "Clear sky glass with soft blue light", False,
  "#E4EFF9", "#F6FAFD", "#10233A", "#5A6B80", "#2E7BD6", "#5FB6F2", "#BFE0F7", "#6FA9DB", "glow"),
 ("calm", "Calm", "Quiet sage greens and paper white, for long focused days", False,
  "#EEF2EC", "#F9FBF7", "#2F3A33", "#76837A", "#6E9A7A", "#C9A66B", "#E9EFE6", "#CFDCCB", "waves"),
 ("classroom", "Classroom", "Teacher Desk's navy and chalk, with a warm amber marker", False,
  "#F4F1E8", "#FFFFFF", "#1D3557", "#5E6B7D", "#1D3557", "#F0A53A", "#F7F4EC", "#E3DDCC", "lines"),
 ("prodark", "Pro Dark", "Studio black with an amber dial light, for editing and mastering", True,
  "#1C1E22", "#141518", "#E6E6E6", "#8E9196", "#F0A53A", "#E23B21", "#121316", "#24262B", "scale"),
 ("xp", "XP", "Rolling green hill and bright blue sky, the classic desktop", False,
  "#ECE9D8", "#FFFFFF", "#000000", "#5F5D52", "#316AC5", "#3C8D2F", "#3B82E0", "#8FC0F2", "hill"),
 ("playful", "Playful", "Bright candy colours and round shapes", False,
  "#FFF4E0", "#FFFFFF", "#2B2620", "#7B6F60", "#FF5C8A", "#2EC4B6", "#FFE3B8", "#FFC4D3", "dots"),
 ("ai", "Godensio AI", "Warm night amber with a glowing spark, from the Godensio AI icon", True,
  "#2A1A0C", "#211509", "#F3E9D2", "#B49E7E", "#F0A53A", "#FFD38C", "#1D150D", "#4A2C10", "spark"),
]
def rgb(h): h = h.lstrip('#'); return f"{int(h[0:2],16)},{int(h[2:4],16)},{int(h[4:6],16)}"
def mix(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))
def pattern(kind, a, b, dark):
    o = .10 if dark else .16
    if kind == "grid": return ''.join(f'<line x1="{x}" y1="600" x2="{960 + (x - 960) * 3}" y2="1080" stroke="{a}" stroke-opacity="{o}"/>' for x in range(-600, 2600, 80)) + ''.join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="{b}" stroke-opacity="{o}"/>' for y in (640, 700, 780, 880, 1000))
    if kind == "tiles": return ''.join(f'<rect x="{120 + (i % 6) * 150}" y="{260 + (i // 6) * 150}" width="140" height="140" fill="{[a, b][i % 2]}" fill-opacity="{.10 + .06 * (i % 3)}"/>' for i in range(18))
    if kind == "glow": return f'<ellipse cx="1500" cy="200" rx="700" ry="380" fill="#fff" fill-opacity=".35"/><ellipse cx="300" cy="900" rx="600" ry="300" fill="{a}" fill-opacity=".18"/>'
    if kind == "waves": return ''.join(f'<path d="M0 {700 + i * 70} C 480 {620 + i * 70}, 1440 {800 + i * 70}, 1920 {700 + i * 70}" fill="none" stroke="{[a, b][i % 2]}" stroke-opacity="{o}" stroke-width="3"/>' for i in range(6))
    if kind == "lines": return ''.join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="{a}" stroke-opacity=".08"/>' for y in range(120, 1080, 44)) + f'<line x1="180" y1="0" x2="180" y2="1080" stroke="{b}" stroke-opacity=".5" stroke-width="2"/>'
    if kind == "scale": return ''.join(f'<rect x="{x * 22}" y="80" width="1.5" height="{34 if x % 5 == 0 else 16}" fill="#F3E9D2" fill-opacity=".25"/>' for x in range(88)) + f'<rect x="1150" y="60" width="3" height="960" fill="{b}" fill-opacity=".7"/>'
    if kind == "hill": return f'<path d="M0 760 C 500 560, 1100 600, 1920 720 L1920 1080 L0 1080Z" fill="#3C8D2F"/><path d="M0 860 C 600 740, 1300 760, 1920 880 L1920 1080 L0 1080Z" fill="#2F7A24" fill-opacity=".6"/><ellipse cx="500" cy="260" rx="260" ry="70" fill="#fff" fill-opacity=".7"/><ellipse cx="1350" cy="180" rx="200" ry="55" fill="#fff" fill-opacity=".6"/>'
    if kind == "dots": return ''.join(f'<circle cx="{(i * 397) % 1920}" cy="{(i * 211) % 1080}" r="{30 + (i * 37) % 90}" fill="{[a, b, "#FFD166"][i % 3]}" fill-opacity=".22"/>' for i in range(26))
    if kind == "spark": return f'<g transform="translate(1440 300) scale(7)"><path d="M0 -12 L3 -3 L12 0 L3 3 L0 12 L-3 3 L-12 0 L-3 -3Z" fill="{a}" fill-opacity=".35"/></g>' + ''.join(f'<circle cx="{(i * 331) % 1920}" cy="{(i * 173) % 1080}" r="2" fill="{b}" fill-opacity=".5"/>' for i in range(60))
    return ''
for (tid, name, desc, dark, win, view, text, inact, acc, acc2, wt, wb, pat) in T:
    Id = "Godensio" + ''.join(p.capitalize() for p in name.replace("Godensio ", "").split())
    # colour scheme
    btn = mix(win, "#FFFFFF" if not dark else "#000000", .25 if not dark else .15)
    def grp(bg, alt):
        return (f"BackgroundAlternate={rgb(alt)}\nBackgroundNormal={rgb(bg)}\nDecorationFocus={rgb(acc)}\nDecorationHover={rgb(acc)}\n"
                f"ForegroundActive={rgb(acc)}\nForegroundInactive={rgb(inact)}\nForegroundLink={rgb(acc)}\nForegroundNegative=218,68,83\n"
                f"ForegroundNeutral=246,116,0\nForegroundNormal={rgb(text)}\nForegroundPositive=39,174,96\nForegroundVisited={rgb(acc2)}\n")
    sel_text = "#FFFFFF" if acc not in ("#F0A53A", "#FFD38C") else "#2B2620"
    colors = (f"[General]\nName=Godensio {name.replace('Godensio ', '')}\nColorScheme={Id}\n\n"
              f"[Colors:Window]\n{grp(win, mix(win, text, .06))}\n[Colors:View]\n{grp(view, mix(view, text, .05))}\n"
              f"[Colors:Button]\n{grp(btn, mix(btn, text, .06))}\n[Colors:Header]\n{grp(mix(win, text, .04), win)}\n"
              f"[Colors:Tooltip]\n{grp(mix(win, text, .08), win)}\n[Colors:Complementary]\n{grp(mix(wt, '#000000', .3), wt)}\n"
              f"[Colors:Selection]\nBackgroundAlternate={rgb(mix(acc, view, .3))}\nBackgroundNormal={rgb(acc)}\nDecorationFocus={rgb(acc)}\nDecorationHover={rgb(acc)}\n"
              f"ForegroundActive={rgb(sel_text)}\nForegroundInactive={rgb(sel_text)}\nForegroundLink={rgb(sel_text)}\nForegroundNegative=218,68,83\nForegroundNeutral=246,116,0\n"
              f"ForegroundNormal={rgb(sel_text)}\nForegroundPositive=39,174,96\nForegroundVisited={rgb(sel_text)}\n\n"
              f"[WM]\nactiveBackground={rgb(mix(win, text, .04))}\nactiveForeground={rgb(text)}\ninactiveBackground={rgb(win)}\ninactiveForeground={rgb(inact)}\n\n"
              f"[KDE]\ncontrast=4\n\n[General]\naccentColor={rgb(acc)}\n")
    os.makedirs(f"{root}/usr/share/color-schemes", exist_ok=True)
    open(f"{root}/usr/share/color-schemes/{Id}.colors", "w").write(colors)
    # wallpaper: gradient, theme pattern, and the Godensio logo watermark (always present, like the launcher)
    wm = LOGO.format(c=text if dark else mix(text, wb, .3), a=acc)
    wall = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1920" height="1080"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{wt}"/><stop offset="1" stop-color="{wb}"/></linearGradient></defs>'
            f'<rect width="1920" height="1080" fill="url(#g)"/>{pattern(pat, acc, acc2, dark)}'
            f'<image x="1420" y="560" width="384" height="384" opacity=".16" xlink:href="{MEDAL}" href="{MEDAL}"/></svg>')
    os.makedirs(f"{root}/usr/share/godensio/branding", exist_ok=True)
    open(f"{root}/usr/share/godensio/branding/wallpaper-{tid}.svg", "w").write(wall)
    # theme preview for the Theme store: wallpaper, a Start panel with live tiles and a taskbar
    tiles = ''.join(f'<rect x="{150 + (i % 4) * 170}" y="{300 + (i // 4) * 170}" width="{330 if i in (0,) else 160}" height="160" rx="8" fill="{[acc, acc2, mix(acc, win, .4), mix(acc2, win, .3)][i % 4]}"/>' for i in (0, 2, 3, 4, 5, 6, 7))
    prev = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1920" height="1080">{wall[wall.index(">") + 1:-6]}'
            f'<rect x="110" y="200" width="760" height="720" rx="18" fill="{win}" fill-opacity=".94"/>'
            f'<g transform="translate(140 222) scale(.85)"><rect width="64" height="64" rx="14" fill="#14161B"/>{LOGO.format(c="#EBE6DB", a="#F0A53A")}</g>'
            f'<text x="210" y="265" font-family="Archivo, sans-serif" font-weight="800" font-size="40" fill="{text}">Godensio</text>{tiles}'
            f'<rect x="0" y="1010" width="1920" height="70" fill="{mix(wt, "#000000", .35) if dark else win}" fill-opacity=".95"/>'
            f'<rect x="20" y="1020" width="50" height="50" rx="10" fill="{acc}"/></svg>')
    pkg = f"{root}/usr/share/plasma/look-and-feel/org.godensio.{tid}"
    os.makedirs(f"{pkg}/contents/previews", exist_ok=True)
    open(f"{pkg}/contents/previews/preview.svg", "w").write(prev)
    json.dump({"KPlugin": {"Id": f"org.godensio.{tid}", "Name": f"Godensio {name.replace('Godensio ', '')}" if not name.startswith("Godensio") else name,
               "Description": desc, "Authors": [{"Name": "Godensio"}], "License": "GPL-2.0+", "Version": "1.0"},
               "KPackageStructure": "Plasma/LookAndFeel", "X-Plasma-MainScript": "defaults"}, open(f"{pkg}/metadata.json", "w"), indent=2)
    open(f"{pkg}/contents/defaults", "w").write(
        f"[kdeglobals][General]\nColorScheme={Id}\naccentColor={rgb(acc)}\nfont=Archivo,10,-1,5,400,0,0,0,0,0\nmenuFont=Archivo,10,-1,5,400,0,0,0,0,0\n\n"
        f"[kdeglobals][Icons]\nTheme=Godensio\n\n[kdeglobals][KDE]\nwidgetStyle=Breeze\n\n[plasmarc][Theme]\nname={'breeze-dark' if dark else 'default'}\n\n"
        f"[kwinrc][org.kde.kdecoration2]\nlibrary=org.kde.breeze\ntheme=Breeze\nButtonsOnLeft=\nButtonsOnRight=IAX\n\n"
        f"[kcminputrc][Mouse]\ncursorTheme=breeze_cursors\n\n[Wallpaper]\nImage=Godensio{tid.capitalize()}\n")
print("themes:", ", ".join(t[1] for t in T))
