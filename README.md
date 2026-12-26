<div align="center">

<img src="docs/images/icon.png" alt="Drakengard 3 Recompiled icon" width="112">

# Drakengard 3 Recompiled-zh

**《龙背上的骑兵3》亚洲版 Ver1.02  Windows 原生移植 —— 简体中文界面，繁体中文游戏文本**

</div>

本分支（fork）基于 [soyjxck/dod3-recomp](https://github.com/soyjxck/dod3-recomp)（MIT 许可），版本 **0.8.12-alpha**（上游 0.8.12 的更新仅为翻译文件；本分支只对应亚洲中文版，故视为已对齐上游），
针对 **亚洲版 1.02（光盘 BCAS20311 / PSN NPHB00633）** 移植，并将启动器、安装向导与界面中文化。

- 完整发布说明、已知问题、许可与致谢：**[RELEASE_NOTES.md](RELEASE_NOTES.md)**
- 下载/安装：本仓库的 Releases 页面 → `Drakengard3-Recompiled-zh-0.8.12-win64.zip`（约 134 MB，**不含任何游戏数据**）
- 平台：Windows 10/11 x86-64

> 本仓库与发布包**不包含任何游戏数据**（贴图、模型、声音、文本、影片、DLC、语音）。你需要自备游戏副本。

## 特点

- **亚洲版 1.02 移植**：101 → 102 地址映射、102 的 PPU/SPU lift菜单补丁、标题/存档 ID（`NPHB00633`）、DLC 路径与安装器。
- **中文**：启动器、安装向导、提示信息为简体中文（`lang/zh.po` 1209/1209）；**游戏文本是官方繁体中文**本分支仅支持官方繁体中文；奖杯名系官方繁体中文；首次运行默认中文。
- **DLC**：6 个序章（Zero / One / Two / Three / Four / Five）、官方「服装配色变更 Costume Color Change」包；`ALL_DLC` 合集包（作为模组安装，DLC 页 6 个序章会亮绿）或自行添加DLC包；**亚洲版 DLC 序章自带日语配音，不需要 DLC Undub，也不需要任何语音包 DLC**。
- 仅 **Windows x86-64**（本分支不提供 macOS / Linux / Android / PS5 版本）。

## 你需要自备

1. **Drakengard 3 亚洲版本体**：PSN 包 `HP0082-NPHB00633_00-DOD3MAINGAME0000`（或解密后的 .iso / 含 `PS3_GAME` 的光盘文件夹，BCAS20311）。
2. **1.02 更新包**：`HP0082-BCAS20311_00-DOD3PATCH0000000-A0102-V0101-PE.pkg`。
3. **DLC**（可选）：
   - 官方 DLC 包（如“服装配色变更”）→ 在安装向导/启动器的 **DLC** 页添加；
   - `ALL_DLC` 合集包/官方DLC包；
   - **DLC Undub** 模组（作者 Canzah、Slow；含 `GAME` 与 `ISO` 的文件夹）→ **亚洲版不需要**（序章 DLC 自带日语配音）；仅作可选兼容。

## 安装

1. 解压发布包到可写目录（不要放进 `Program Files`），运行 `dod3.exe`。
2. 安装向导：
   - **游戏文件**：Add Files 添加亚洲版本体（.pkg 或解密 .iso）；Add Files 添加 1.02 PKG更新包；
   - **DLC**（可选）：Add DLC Packages 添加官方 DLC 包；
   - **Mods**（可选）：Add Files 添加 `ALL_DLC` 合集包（DLC Undub 非必需，可省略）；
   - 点 **Install**，等完成。
3. 完成后在启动器点 **Play**。之后还可以在启动器的 DLC / Mods 页继续添加。

> 「游戏文件」页的 **Add Folder…** 只用于含 `PS3_GAME` 的光盘文件夹；`.pkg` 用 **Add Files…**；模组/Undub 文件夹在「模组」页用 **Add Folder…**。

**存档**：`gamedata/dev_hdd0/home/00000001/savedata/NPHB00633-SAVE`（首次运行游戏会自动建好目录）。建议使用亚洲版存档。

**默认设置**（`dod3.default.ini`，首次运行复制成 `dod3.ini`）：`DOD3_UI_LANGUAGE = zh`、`DOD3_LANGUAGE = zh-t`、`DOD3_FPS = 60`；画面默认**无边框**（`RSX_DISPLAY = borderless`）、渲染 1920×1080（`RSX_SCALE = 1.5`）、窗口/输出 1920×1080（`RSX_WINDOW = 1920x1080`）、升采样关闭、锐化关闭（`RSX_UPSCALE_SHARPNESS = 0`）。

## 已知问题（详见 [RELEASE_NOTES.md](RELEASE_NOTES.md)）

- 手柄（Xbox 配列）：战斗前固定视角的「交談」提示显示 Ⓐ，实际要按 **B**（○）才会交谈；其余（标题/菜单确认、对话推进 A，战斗 A 跳 / B 防，X/Y、肩键、摇杆、十字键）正常。
- 两个光照环境更新例程（`UpdateStaticEnvironment` / `TickLightEnvironment`）仍走 lifted 原版代码路径（与 102 原版行为一致；native 重写与 102 不一致，未启用）。
- 极少数 `.pkg` 的 EDAT/RIF 加密边界情况未全部测试。

## 从源码构建

本分支面向 Windows x64，构建前需要生成 102 的 lift 与 decomp 体（`recompiled_asia102`、`decomp_asia102` 等为生成物，不在仓库内）。
整体流程与上游相同，见上游的 [Building](https://github.com/soyjxck/dod3-recomp#building)；上游仓库与本仓库的 `CMakeLists.txt` 已含 102 目标的适配。

## 致谢

- **上游 Drakengard 3 Recompiled** — [soyjxck](https://github.com/soyjxck/dod3-recomp) 与贡献者们（MIT）
- **ps3recomp** — Ned Heller / sp00nznet（MIT）
- **RPCS3**、**XenonRecomp / Unleashed Recompiled**、**King Kong Recompiled**、**Mihawk-99**、**Luma**、**dieg-go**、**bucanero** 等（以及 DLSS / FSR / XeSS 等第三方，详见 [RELEASE_NOTES.md](RELEASE_NOTES.md) 的 Credits 与 `THIRD_PARTY_NOTICES.md`）
- **DLC Undub** — Canzah、Slow（0.707）
- Dear ImGui、Inter、SDL3、zlib、rcheevos 等

完整清单与许可说明见 [RELEASE_NOTES.md](RELEASE_NOTES.md)。

## 许可与声明

- 本分支以 **MIT** 许可发布；原始版权声明见 [LICENSE.txt](LICENSE.txt)（Copyright (c) 2026 soyjxck and the dod3-recomp contributors）。
- 本项目与 Square Enix、Access Games、Sony Interactive Entertainment 无关联，也未获其认可。


---

# English

**Drakengard 3 (Asian release Ver1.02) — native Windows port — Simplified Chinese interface, Traditional Chinese game text**

This fork is based on [soyjxck/dod3-recomp](https://github.com/soyjxck/dod3-recomp) (MIT licence), version **0.8.12-alpha** (upstream 0.8.12 only updated translation files; this branch covers only the Asian Chinese release, so it is considered aligned with upstream). It ports **Asian release 1.02 (disc BCAS20311 / PSN NPHB00633)** and localizes the launcher, setup wizard and interface into Chinese.

- Full release notes, known issues, licence and credits: **[RELEASE_NOTES.md](RELEASE_NOTES.md)**
- Download / install: the Releases page of this repository → `Drakengard3-Recompiled-zh-0.8.12-win64.zip` (about 134 MB, **no game data included**)
- Platform: Windows 10/11 x86-64

> This repository and its releases **contain no game data** (textures, models, sound, text, movies, DLC, voice). You need to bring your own copy of the game.

## Features

- **Asian 1.02 port**: 101 → 102 address mapping; 102 PPU/SPU lift, menu patches, title/save ID (`NPHB00633`), DLC paths and installer.
- **Chinese**: launcher, setup wizard and messages are in Simplified Chinese (`lang/zh.po` 1209/1209); **the game text is the official Traditional Chinese** — this branch supports the official Traditional Chinese only; trophy names are the official Traditional Chinese; Chinese is the default on first run.
- **DLC**: the six prologue chapters (Zero / One / Two / Three / Four / Five), the official "Costume Color Change" package; the `ALL_DLC` bundle (installed as a mod; the six prologues show green on the DLC page) or your own DLC packages; **the Asian DLC prologues already have Japanese voices natively — no DLC Undub and no voice pack DLC needed**.
- **Windows x86-64 only** (this branch does not provide macOS / Linux / Android / PS5 builds).

## What you need

1. **Drakengard 3 Asian base game**: PSN package `HP0082-NPHB00633_00-DOD3MAINGAME0000` (or a decrypted .iso / a disc folder holding `PS3_GAME`, BCAS20311).
2. **1.02 update package**: `HP0082-BCAS20311_00-DOD3PATCH0000000-A0102-V0101-PE.pkg`.
3. **DLC** (optional):
   - official DLC packages (e.g. "Costume Color Change") → add them on the **DLC** page of the setup / launcher;
   - the `ALL_DLC` bundle / official DLC packages;
   - the **DLC Undub** mod (by Canzah and Slow; the folder holding `GAME` and `ISO`) → **not needed on the Asian release** (its DLC prologues have Japanese voices natively); kept only as optional compatibility.

## Install

1. Unzip the release into a writable folder (not `Program Files`) and run `dod3.exe`.
2. Setup wizard:
   - **Game Files**: Add Files for the Asian base game (.pkg or decrypted .iso); Add Files for the 1.02 PKG update package;
   - **DLC** (optional): Add DLC Packages for official DLC packages;
   - **Mods** (optional): Add Files for the `ALL_DLC` bundle (DLC Undub is not needed and can be skipped);
   - press **Install** and wait.
3. Press **Play** in the launcher when done. More DLC / mods can be added later from the launcher's DLC / Mods pages.

> On the "Game Files" page **Add Folder…** is only for a disc folder holding `PS3_GAME`; `.pkg` files use **Add Files…**; mod folders (including the Undub) use **Add Folder…** on the "Mods" page.

**Saves**: `gamedata/dev_hdd0/home/00000001/savedata/NPHB00633-SAVE` (the game creates the folder on first run). An Asian save is recommended.

**Default settings** (`dod3.default.ini`, copied to `dod3.ini` on first run): `DOD3_UI_LANGUAGE = zh`, `DOD3_LANGUAGE = zh-t`, `DOD3_FPS = 60`; picture defaults to **borderless** (`RSX_DISPLAY = borderless`), 1920×1080 rendering (`RSX_SCALE = 1.5`), 1920×1080 window/output (`RSX_WINDOW = 1920x1080`), upscaling off, sharpening off (`RSX_UPSCALE_SHARPNESS = 0`).

## Known issues (see [RELEASE_NOTES.md](RELEASE_NOTES.md))

- Gamepad (Xbox layout): in the fixed-camera scene before some battles the "Talk" prompt shows Ⓐ but talking actually needs **B** (Circle); everything else (title/menu confirm, dialogue advance A, battle A jump / B defend, X/Y, shoulder buttons, sticks, D-pad) works.
- The two light-environment update routines (`UpdateStaticEnvironment` / `TickLightEnvironment`) still run the lifted original-code path (same behaviour as the 102 original; the native rewrite does not match the 102 original and is not enabled).
- A few `.pkg` EDAT/RIF encryption edge cases were not fully tested.

## Building from source

This branch targets Windows x64. The 102 lift and decomp bodies (`recompiled_asia102`, `decomp_asia102` etc. are generated, not in the repository) must be generated before building. The overall process is the same as upstream — see upstream's [Building](https://github.com/soyjxck/dod3-recomp#building); the upstream repository's and this repository's `CMakeLists.txt` already include the 102 target adaptation.

## Credits

- **Upstream Drakengard 3 Recompiled** — [soyjxck](https://github.com/soyjxck/dod3-recomp) and contributors (MIT)
- **ps3recomp** — Ned Heller / sp00nznet (MIT)
- **RPCS3**, **XenonRecomp / Unleashed Recompiled**, **King Kong Recompiled**, **Mihawk-99**, **Luma**, **dieg-go**, **bucanero** and others (plus DLSS / FSR / XeSS and other third parties — see the Credits in [RELEASE_NOTES.md](RELEASE_NOTES.md) and `THIRD_PARTY_NOTICES.md`)
- **DLC Undub** — Canzah, Slow (0.707)
- Dear ImGui, Inter, SDL3, zlib, rcheevos and others

The full list and licence notes are in [RELEASE_NOTES.md](RELEASE_NOTES.md).

## Licence and notice

- This branch is released under the **MIT** licence; the original copyright notice is in [LICENSE.txt](LICENSE.txt) (Copyright (c) 2026 soyjxck and the dod3-recomp contributors).
- This project is not affiliated with or endorsed by Square Enix, Access Games or Sony Interactive Entertainment.
