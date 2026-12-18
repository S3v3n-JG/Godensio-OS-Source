#!/usr/bin/env python3
"""A full Godensio OS installation, done like a person would, with a screenshot after every step."""
import os, sys, time, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from qmp import VM
out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
vm = VM('/tmp/qmp.sock'); n = [0]
def shot(name):
    n[0] += 1; p = f'{out}/{n[0]:02d}-{name}'
    vm.shot(p + '.ppm'); subprocess.run(['convert', p + '.ppm', p + '.png']); os.remove(p + '.ppm')
def nxt(name, wait=4): vm.keys('alt', 'n'); time.sleep(wait); shot(name)
stage = os.environ.get('STAGE', 'explore')
time.sleep(12); shot('boot-menu'); vm.keys('ret'); time.sleep(150); shot('setup-open')
nxt('location'); nxt('keyboard'); nxt('partitions', 6)
# Erase disk: the option is chosen by clicking it (coordinates from the screenshots)
ex, ey = map(int, os.environ.get('ERASE_AT', '0,0').split(','))
if ex: vm.click(ex, ey); time.sleep(3); shot('erase-chosen')
nxt('users', 5)
# Users page: full name first, then login name, computer name, password, repeat
vm.type('Test Person'); vm.keys('tab'); time.sleep(.5)
shot('users-name')
for i in range(int(os.environ.get('TABS_TO_PASSWORD', '2'))): vm.keys('tab')
vm.type('godensio1'); vm.keys('tab'); vm.type('godensio1'); time.sleep(1); shot('users-filled')
nxt('summary', 5)
vm.keys('alt', 'i'); time.sleep(3); shot('confirm')
vm.keys('ret'); time.sleep(5); shot('installing')
for m in range(1, 31):
    time.sleep(60); shot(f'install-{m:02d}min')
    if os.path.exists('/tmp/stop'): break
