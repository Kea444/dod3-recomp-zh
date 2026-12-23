#!/usr/bin/env python3
"""Write src/ui/lang_glyphs.h: the non-ASCII characters the Chinese catalogue and
the disc's official trophy text use (the glyph range look.cpp merges into Inter).
Run again when lang/zh.po changes: python tools/lang_glyphs.py"""
import re, struct
ROOT = __file__.rsplit('tools', 1)[0]
cps = set()
for line in open(ROOT + 'lang/zh.po', encoding='utf-8'):
    m = re.match(r'(?:msgid|msgstr(?:\[\d+\])?)\s+"(.*)"\s*$', line)
    if m:
        cps.update(ord(c) for c in m.group(1) if ord(c) >= 0x80)
trp = ROOT + 'out/install_test/game/disc/PS3_GAME/TROPDIR/NPWR04682_00/TROPHY.TRP'
try:
    b = open(trp, 'rb').read()
    count, esize = struct.unpack('>II', b[0x10:0x18])
    for i in range(count):
        e = b[0x40 + i * esize:0x40 + (i + 1) * esize]
        if e[:32].split(b'\0')[0] == b'TROP_10.SFM':
            off, sz = struct.unpack('>QQ', e[0x20:0x30])
            cps.update(ord(c) for c in b[off:off + sz].decode('utf-8', 'ignore') if ord(c) >= 0x80)
except OSError:
    pass
cps.update((0x00B7, 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2026, 0x3001, 0x3002, 0xFF01,
            0xFF08, 0xFF09, 0xFF0C, 0xFF1A, 0xFF1B, 0xFF1F, 0x300A, 0x300B))
ranges = []
for c in sorted(cps):
    if ranges and c == ranges[-1][1] + 1: ranges[-1][1] = c
    else: ranges.append([c, c])
out = ['/* Generated from lang/zh.po and the disc TROPHY.TRP by tools/lang_glyphs.py. */',
       '#pragma once', '#include "imgui.h"', 'static const ImWchar kZhGlyphs[] = {']
line = []
for a, b in ranges:
    line.append('0x%04X, 0x04%X,' % (a, b) if False else '0x%04X, 0x%04X,' % (a, b))
    if len(line) == 6: out.append('    ' + ' '.join(line)); line = []
if line: out.append('    ' + ' '.join(line))
out += ['    0,', '};']
open(ROOT + 'src/ui/lang_glyphs.h', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('src/ui/lang_glyphs.h:', len(cps), 'codepoints,', len(ranges), 'ranges')
