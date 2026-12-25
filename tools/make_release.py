#!/usr/bin/env python3
"""Assemble the launcher/runtime-only release folder for Drakengard 3 Recompiled-zh.

No game data is copied: no EBOOT/ELF, no game/ tree, no gamedata, no DLC, no voice data.
Users bring their own Asian 1.02 game copy, update and DLC packages via the setup.
"""
import os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "out", "package", "Drakengard3-Asia102")
OUT = os.path.join(ROOT, "out", "release", "Drakengard3-Recompiled-zh-0.8.11-win64")
EXE = os.path.join(ROOT, "build_asia102", "dod3.exe")

FILES = ["SDL3.dll", "z.dll", "gamecontrollerdb.txt", "photomode_logo.png", "recomplauncher.json",
         "LICENSE.txt", "THIRD_PARTY_NOTICES.md"]
DIRS = ["shaders"]

DEFAULT_INI = """# Drakengard 3 Recompiled-zh default settings (copied to dod3.ini on first run)
DOD3_UI_LANGUAGE = zh
DOD3_LANGUAGE = zh-s
DOD3_FPS = 60
RSX_SCALE = 1.5
RSX_WINDOW = 1920x1080
"""

README = """龙背上的骑兵3 亚洲版 1.02 移植 —— Drakengard 3 Recompiled-zh

本发布包只含移植程序与着色器，不含任何游戏数据。
你需要自备：Drakengard 3 亚洲版（光盘 BCAS20311 或 PSN 版 NPHB00633）、1.02 更新包、以及你自己拥有的 DLC。
（权利声明见 RELEASE_NOTES.md / README.md）

使用步骤：
1. 解压到可写目录（不要放进 Program Files）。
2. 运行 dod3.exe，打开安装向导；用 Add Files 添加：你的游戏本体 pkg、1.02 更新 pkg、你拥有的 DLC pkg；
   可选：DLC Undub 日语配音 mod（需先有日语语音包）。
3. 安装完成后再次运行 dod3.exe，进启动器 Play 即可。

包含：dod3.exe、SDL3.dll、z.dll、shaders/、gamecontrollerdb.txt、photomode_logo.png、recomplauncher.json、
dod3.default.ini（首次运行生成 dod3.ini）、LICENSE.txt、THIRD_PARTY_NOTICES.md。
"""

def main():
    if not os.path.isfile(EXE):
        sys.exit("missing " + EXE)
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copy2(EXE, os.path.join(OUT, "dod3.exe"))
    for f in FILES:
        s = os.path.join(PKG, f)
        if os.path.isfile(s):
            shutil.copy2(s, os.path.join(OUT, f))
        else:
            print("skip missing", f)
    for d in DIRS:
        s = os.path.join(PKG, d)
        if os.path.isdir(s):
            shutil.copytree(s, os.path.join(OUT, d))
    open(os.path.join(OUT, "dod3.default.ini"), "w", encoding="gbk", newline="\r\n").write(DEFAULT_INI)
    open(os.path.join(OUT, "README-zh.txt"), "w", encoding="gbk", newline="\r\n").write(README)
    rel = os.path.join(ROOT, "RELEASE_NOTES.md")
    if os.path.isfile(rel):
        shutil.copy2(rel, os.path.join(OUT, "RELEASE_NOTES.md"))
    print("release folder:", OUT)

if __name__ == "__main__":
    main()
