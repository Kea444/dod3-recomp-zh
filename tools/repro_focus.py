#!/usr/bin/env python3
"""Reproduce the launcher 'hung after losing focus': find the launcher window,
steal the foreground to another window, then poll hung state + WM_NULL."""
import ctypes, ctypes.wintypes as w, time, sys
u = ctypes.windll.user32
u.IsHungAppWindow.restype = ctypes.c_bool
EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, w.HWND, w.LPARAM)

def windows():
    out = []
    def cb(h, l):
        buf = ctypes.create_unicode_buffer(256); u.GetWindowTextW(h, buf, 256)
        pid = w.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(pid))
        if buf.value and u.IsWindowVisible(h): out.append((h, pid.value, buf.value))
        return True
    u.EnumWindows(EnumProc(cb), 0)
    return out

def find_launcher():
    for h, pid, t in windows():
        if t.startswith('Drakengard 3 Recompiled') and pid != 2112: return h
    return 0

h = 0
for _ in range(60):
    h = find_launcher()
    if h: break
    time.sleep(0.5)
print('launcher', hex(h)); sys.stdout.flush()
if not h: sys.exit(1)
log = open(sys.argv[1] if len(sys.argv) > 1 else 'out/repro_focus.log', 'w', encoding='utf-8', buffering=1)
def put(s): log.write(time.strftime('%H:%M:%S') + ' ' + s + '\n')
put('launcher %x fg=%d hung=%d' % (h, u.GetForegroundWindow() == h, u.IsHungAppWindow(h)))
# wait until it is foreground
for _ in range(40):
    if u.GetForegroundWindow() == h: break
    time.sleep(0.25)
put('fg at start: %d' % (u.GetForegroundWindow() == h))
# steal foreground: another visible top-level window
other = 0
for hh, pid, t in windows():
    if hh != h and pid != 0 and not t.startswith('Drakengard 3 Recompiled'):
        other = hh; break
put('stealing foreground to %x (%d)' % (other, other != 0))
fg = u.GetForegroundWindow()
ft = u.GetWindowThreadProcessId(fg, None)
ct = ctypes.windll.kernel32.GetCurrentThreadId()
u.AttachThreadInput(ct, ft, True)
u.ShowWindow(other, 5)
r = u.SetForegroundWindow(other)
u.AttachThreadInput(ct, ft, False)
put('SetForegroundWindow -> %d, now fg=%d (launcher=%d)' % (r, u.GetForegroundWindow() == other, u.GetForegroundWindow() == h))
last = None
r = ctypes.c_size_t(); u.SendMessageTimeoutW.restype = ctypes.c_ssize_t
t0 = time.time()
while time.time() - t0 < 60:
    hung = u.IsHungAppWindow(h); fgl = u.GetForegroundWindow() == h
    if (hung, fgl) != last:
        put('hung=%d fg=%d' % (hung, fgl)); last = (hung, fgl)
    time.sleep(0.2)
put('done')
