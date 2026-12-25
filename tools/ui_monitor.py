#!/usr/bin/env python3
"""Poll the launcher window's title and hung state (IsHungAppWindow) every 250 ms
and log changes with timestamps. For the intermittent 'Not Responding' report."""
import ctypes, ctypes.wintypes as w, time, sys
u = ctypes.windll.user32
EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, w.HWND, w.LPARAM)
u.IsHungAppWindow.restype = ctypes.c_bool
found = {}

def scan(h, l):
    buf = ctypes.create_unicode_buffer(512)
    u.GetWindowTextW(h, buf, 512)
    if buf.value.startswith('Drakengard 3 Recompiled'):
        pid = w.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(pid))
        found[h] = (pid.value, buf.value)
    return True

last = {}
out = open(sys.argv[1] if len(sys.argv) > 1 else 'out/ui_monitor.log', 'w', encoding='utf-8', buffering=1)
end = time.time() + float(sys.argv[2]) if len(sys.argv) > 2 else time.time() + 3600
while time.time() < end:
    found.clear()
    u.EnumWindows(EnumProc(scan), 0)
    now = time.strftime('%H:%M:%S')
    for h, (pid, title) in list(found.items()):
        hung = bool(u.IsHungAppWindow(h))
        fg = (u.GetForegroundWindow() == h)
        key = (pid, title, hung, fg)
        if last.get(h) != key:
            out.write('%s hwnd=%x pid=%d hung=%d fg=%d title=%r\n' % (now, h, pid, hung, fg, title))
            last[h] = key
    time.sleep(0.25)
