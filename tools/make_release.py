#!/usr/bin/env python3
"""Assemble the launcher/runtime-only release folder for Drakengard 3 Recompiled-zh.

No game data is copied: no EBOOT/ELF, no game/ tree, no gamedata, no DLC, no voice data.
Users bring their own Asian 1.02 game copy, update and DLC packages via the setup.
"""
import os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build_asia102")
# runtime files come from the build dir; shaders, config and notices from the repository
SOURCES = [BUILD, ROOT]
OUT = os.path.join(ROOT, "out", "release", "Drakengard3-Recompiled-zh-0.8.12-win64")
EXE = os.path.join(BUILD, "dod3.exe")

FILES = [("SDL3.dll", "SDL3.dll"), ("z.dll", "z.dll"), ("gamecontrollerdb.txt", "gamecontrollerdb.txt"),
         ("photomode_logo.png", "photomode_logo.png"), ("recomplauncher.json", "recomplauncher.json"),
         ("LICENSE", "LICENSE.txt"), ("THIRD_PARTY_NOTICES.md", "THIRD_PARTY_NOTICES.md")]
DIRS = ["shaders"]

DEFAULT_INI = """# Drakengard 3 Recompiled-zh default settings (copied to dod3.ini on first run)
DOD3_UI_LANGUAGE = zh
DOD3_LANGUAGE = zh-s
RSX_DISPLAY = borderless
RSX_SCALE = 1.5
RSX_WINDOW = 1920x1080
DOD3_FPS = 60
RSX_UPSCALE_SHARPNESS = 0
"""

README = """龙背上的骑兵3 亚洲版 1.02 移植 —— Drakengard 3 Recompiled-zh

本发布包只含移植程序与着色器，不含任何游戏数据。
你需要自备：Drakengard 3 亚洲版本体（光盘 BCAS20311 或 PSN 版 NPHB00633）、1.02 更新包、以及你自己拥有的 DLC。
（权利声明、已知问题、致谢见 RELEASE_NOTES.md）

使用步骤：
1. 解压到可写目录（不要放进 Program Files）。
2. 运行 dod3.exe，打开安装向导：
   - 「游戏文件」页：Add Files 添加 亚洲版本体 pkg（或解密的 .iso）和 1.02 更新 pkg；
   - 「DLC」页：Add DLC Packages 添加你拥有的官方 DLC 包（如 服装配色变更）；
   - 「模组」页：Add Files 添加 ALL_DLC 合集包；Add Folder 添加 DLC Undub 文件夹（含 GAME 与 ISO 的那个）。
     注意：「游戏文件」页的 Add Folder 只用于含 PS3_GAME 的光盘文件夹。
3. 安装完成后再次运行 dod3.exe，进启动器点 Play 即可。
   DLC 序章的日语配音来自 DLC Undub（不需要额外的日语语音包 DLC）。

包含：dod3.exe、SDL3.dll、z.dll、shaders/、gamecontrollerdb.txt、photomode_logo.png、recomplauncher.json、
dod3.default.ini（首次运行生成 dod3.ini，默认中文）、README-zh.txt、RELEASE_NOTES.md、LICENSE.txt、THIRD_PARTY_NOTICES.md。
"""

def main():
    if not os.path.isfile(EXE):
        sys.exit("missing " + EXE)
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copy2(EXE, os.path.join(OUT, "dod3.exe"))
    for src_name, dst_name in FILES:
        s = next((os.path.join(d, src_name) for d in SOURCES if os.path.isfile(os.path.join(d, src_name))), None)
        if s is None:
            sys.exit("missing release file: " + src_name)
        shutil.copy2(s, os.path.join(OUT, dst_name))
    for d in DIRS:
        s = next((os.path.join(x, d) for x in SOURCES if os.path.isdir(os.path.join(x, d))), None)
        if s is None:
            sys.exit("missing release dir: " + d)
        shutil.copytree(s, os.path.join(OUT, d))
    open(os.path.join(OUT, "dod3.default.ini"), "w", encoding="gbk", newline="\r\n").write(DEFAULT_INI)
    open(os.path.join(OUT, "README-zh.txt"), "w", encoding="gbk", newline="\r\n").write(README)
    rel = os.path.join(ROOT, "RELEASE_NOTES.md")
    if os.path.isfile(rel):
        shutil.copy2(rel, os.path.join(OUT, "RELEASE_NOTES.md"))
    print("release folder:", OUT)

if __name__ == "__main__":
    main()
