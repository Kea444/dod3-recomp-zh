#!/usr/bin/env python3
"""Make a ready-to-play Asia 1.02 package: the port + the installed game + DLC.

    python tools/package_asia102.py [--out DIR] [--zip]

Starts from out/install_test (the installed game, with the DLC we verified) and
build_asia102 (the exe). Saves, settings, logs and caches are left out.
"""
import argparse, os, shutil, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'out', 'install_test')
BUILD = os.path.join(ROOT, 'build_asia102')
DEFAULT_OUT = os.path.join(ROOT, 'out', 'package', 'Drakengard3-Asia102')

# (source, relative destination)
FILES = [
    (os.path.join(BUILD, 'dod3.exe'), 'dod3.exe'),
    (os.path.join(BUILD, 'SDL3.dll'), 'SDL3.dll'),
    (os.path.join(BUILD, 'z.dll'), 'z.dll'),
    (os.path.join(BUILD, 'gamecontrollerdb.txt'), 'gamecontrollerdb.txt'),
    (os.path.join(BUILD, 'photomode_logo.png'), 'photomode_logo.png'),
    (os.path.join(ROOT, 'recomplauncher.json'), 'recomplauncher.json'),
    (os.path.join(ROOT, 'THIRD_PARTY_NOTICES.txt'), 'THIRD_PARTY_NOTICES.txt'),
    (os.path.join(ROOT, 'LICENSE'), 'LICENSE.txt'),
    (os.path.join(BASE, 'elf', 'EBOOT_ASIA102.ELF'), os.path.join('elf', 'EBOOT_ASIA102.ELF')),
]
# directories copied whole
DIRS = [
    (os.path.join(ROOT, 'shaders'), 'shaders'),
    (os.path.join(BASE, 'game'), 'game'),
]
# gamedata: skip saves (dev_hdd0/home/*/savedata) and trophy unlocks
SKIP_PARTS = ('savedata',)


def skip(rel):
    parts = rel.replace('\\', '/').split('/')
    if any(p in SKIP_PARTS for p in parts):
        return True
    if 'trophies' in parts and parts[-1].lower().endswith('.json'):
        return True
    return parts[-1].lower() in ('dod3.ini', 'dod3.log', 'dod3.prev.log')


def copy_tree(src, dst, total=None):
    n = 0
    for d, ds, fs in os.walk(src):
        rel = os.path.relpath(d, src)
        if rel == '.':
            rel = ''
        if any(skip(os.path.join(rel, f)) for f in ()):  # placeholder, per-file below
            pass
        os.makedirs(os.path.join(dst, rel), exist_ok=True)
        for f in fs:
            r = os.path.join(rel, f)
            if skip(r):
                continue
            shutil.copy2(os.path.join(d, f), os.path.join(dst, r))
            n += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=DEFAULT_OUT)
    ap.add_argument('--zip', action='store_true')
    a = ap.parse_args()
    out = os.path.abspath(a.out)
    if os.path.exists(out):
        sys.exit('refusing to overwrite: %s' % out)
    os.makedirs(out)
    for src, rel in FILES:
        if not os.path.exists(src):
            sys.exit('missing: %s' % src)
        os.makedirs(os.path.dirname(os.path.join(out, rel)) or out, exist_ok=True)
        shutil.copy2(src, os.path.join(out, rel))
    for src, rel in DIRS:
        n = copy_tree(src, os.path.join(out, rel))
        print('copied %d files: %s -> %s' % (n, src, rel))
    n = copy_tree(os.path.join(BASE, 'gamedata'), os.path.join(out, 'gamedata'))
    print('copied %d files: gamedata (no saves)' % n)
    with open(os.path.join(out, 'README-zh.txt'), 'w', encoding='utf-8', newline='\r\n') as f:
        f.write('''龙背上的骑兵3 亚洲版 1.02 移植（Recompiled）——免安装包

直接运行 dod3.exe 即可（启动器 -> 开始游戏）。
游戏语言/语音：在游戏里 Change Outfits/Music > Voice 或启动器 Settings 里切换。

包含：
- dod3.exe、SDL3.dll、z.dll 及 shaders/（渲染所需）
- game/ 已安装的游戏本体 + 1.02 更新 + DLC（含 6 个序章与服装配色变更）
- gamedata/（不含存档与奖杯解锁记录）
- elf/EBOOT_ASIA102.ELF

本包不包含任何存档；原来是你的存档请放回 gamedata/dev_hdd0/home/00000001/savedata/。
''')
    print('package at', out)
    if a.zip:
        z = out + '.zip'
        print('zipping ->', z)
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_STORED, allowZip64=True) as zf:
            for d, ds, fs in os.walk(out):
                for f in fs:
                    p = os.path.join(d, f)
                    zf.write(p, os.path.relpath(p, out))
        print('zip done: %.1f MB' % (os.path.getsize(z) / 1048576))


if __name__ == '__main__':
    main()
