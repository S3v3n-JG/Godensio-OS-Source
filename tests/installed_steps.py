#!/usr/bin/env python3
"""After installing: start the installed Godensio OS from its own disk, sign in, open Start."""
import os, sys, time, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from qmp import VM
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
vm = VM('/tmp/qmp.sock'); n = [0]
def shot(name):
    n[0] += 1; p = f'{out}/{n[0]:02d}-{name}'
    vm.shot(p + '.ppm'); subprocess.run(['convert', p + '.ppm', p + '.png']); os.remove(p + '.ppm')
for t in (4, 8, 14, 25): time.sleep(t - {4: 0, 8: 4, 14: 8, 25: 14}[t]); shot(f'starting-{t}s')
time.sleep(20)
time.sleep(60); shot('sign-in')
vm.type('godensio1'); vm.keys('ret'); time.sleep(45); shot('desktop')
vm.keys('meta_l'); time.sleep(4); shot('start-open')
# Start from its taskbar button, then open Office Desk by typing its name
vm.click(35, 768); time.sleep(4); shot('start-clicked')
vm.click(140, 220); time.sleep(40); shot('office-tile'); vm.keys('alt', 'f4'); time.sleep(3)
vm.click(35, 768); time.sleep(4)
vm.type('office'); time.sleep(3); shot('start-search'); vm.keys('ret'); time.sleep(30); shot('office-desk')
vm.keys('alt', 'f4'); time.sleep(3)
# Firefox from the taskbar, then a video (H.264 MP4) to check playback
vm.click(141, 768); time.sleep(25); shot('firefox')
vm.keys('ctrl', 'l'); time.sleep(1)
for ch in 'https://www.w3schools.com/html/mov_bbb.mp4':
    m = {':': ('shift', 'semicolon'), '/': ('slash',), '.': ('dot',), '_': ('shift', 'minus')}
    vm.keys(*m[ch]) if ch in m else vm.keys(ch)
vm.keys('ret'); time.sleep(12); shot('video-3s'); time.sleep(4); shot('video-7s')
