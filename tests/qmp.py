#!/usr/bin/env python3
"""Drives a QEMU machine like a person: screenshots, key presses, typing and mouse clicks (QMP)."""
import json, socket, sys, time
class VM:
    def __init__(s, path):
        s.s = socket.socket(socket.AF_UNIX); s.s.connect(path); s.f = s.s.makefile('rw')
        s.f.readline(); s.cmd('qmp_capabilities')
    def cmd(s, name, **args):
        s.f.write(json.dumps({'execute': name, 'arguments': args}) + '\n'); s.f.flush()
        while True:
            r = json.loads(s.f.readline())
            if 'return' in r or 'error' in r: return r
    def shot(s, path): return s.cmd('screendump', filename=path)
    def keys(s, *names, hold=60):
        ev = [{'type': 'key', 'data': {'down': True, 'key': {'type': 'qcode', 'data': n}}} for n in names]
        s.cmd('input-send-event', events=ev); time.sleep(hold / 1000)
        s.cmd('input-send-event', events=[{'type': 'key', 'data': {'down': False, 'key': {'type': 'qcode', 'data': n}}} for n in reversed(names)])
        time.sleep(0.15)
    def type(s, text):
        special = {' ': 'spc', '-': 'minus', '.': 'dot', '@': None, '_': None}
        for ch in text:
            if ch.isupper(): s.keys('shift', ch.lower())
            elif ch.isdigit() or ch.isalpha(): s.keys(ch)
            elif ch == '!': s.keys('shift', '1')
            else: s.keys(special[ch])
    def click(s, x, y, W=None, H=None):
        import os
        W, H = W or int(os.environ.get('SCREEN_W', 1280)), H or int(os.environ.get('SCREEN_H', 800))
        ax, ay = int(x * 32767 / (W - 1)), int(y * 32767 / (H - 1))
        s.cmd('input-send-event', events=[{'type': 'abs', 'data': {'axis': 'x', 'value': ax}}, {'type': 'abs', 'data': {'axis': 'y', 'value': ay}}])
        time.sleep(0.2)
        for down in (True, False):
            s.cmd('input-send-event', events=[{'type': 'btn', 'data': {'down': down, 'button': 'left'}}]); time.sleep(0.1)
        time.sleep(0.5)
