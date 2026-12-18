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
for t in (10, 25, 45): time.sleep(t - (0 if t == 10 else 0)); shot(f'starting-{t}s')
time.sleep(60); shot('sign-in')
vm.type('godensio1'); vm.keys('ret'); time.sleep(45); shot('desktop')
vm.keys('meta_l'); time.sleep(4); shot('start-open')
