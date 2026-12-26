# Drakengard 3 Recompiled-zh — v0.8.12-alpha 发布说明 / Release notes

**龙背上的骑兵3（Drakengard 3）亚洲版 1.02 的 Windows 原生移植，带中文文本。**
基于 [soyjxck/dod3-recomp](https://github.com/soyjxck/dod3-recomp)（MIT 许可）制作，是它的一个分支（fork）。版本 **0.8.12-alpha**：上游 0.8.12-alpha 的更新仅为翻译文件，本分支只对应亚洲中文版，视为已对齐上游。

**A native Windows port of Drakengard 3 (Asian release v1.02) with Chinese text.**
A fork of [soyjxck/dod3-recomp](https://github.com/soyjxck/dod3-recomp) (MIT), version **0.8.12-alpha**: upstream 0.8.12 only updated translation files, and this branch targets the Asian Chinese release only, so it counts as aligned with upstream.

> 下面先中文、后英文，两部分的章节与条目一一对应。 / Chinese first, then English; the sections and bullets mirror each other.

---

# 中文

- 对应游戏版本：亚洲版 **1.02**（光盘 **BCAS20311** / PSN **NPHB00633**）
- 发布文件：`Drakengard3-Recompiled-zh-0.8.12-win64.zip`（约 134 MB，**不含任何游戏资产，包括但不限于游戏本体、纹理、模型、声音、CG、文本等**）
- 系统：Windows 10/11 x86-64（与上游 dod3-recomp 相同的运行环境要求）

## What is this

- 用亚洲版游戏文件，在 Windows 上原生运行《龙背上的骑兵3》亚洲版Ver.1.02：启动器、画面/系统设置、DLC 章节、DLC 日语配音（官方自带）、中文界面（`lang/zh.po`）和中文文本（来自官方繁体中文文本）。
- 本仓库与发布包中**不包含任何游戏数据**（贴图、模型、声音、文本、影片、DLC 文件、日语语音数据）。

## 本版内容（Drakengard 3 Recompiled-zh 0.8.12-alpha）

### 亚洲版 1.02 移植
- 建立 101 → 102 地址映射，生成 102 的 PPU/SPU lift（`recompiled_asia102`、`spu/`），适配 CMake / `eboot.h` / 补丁 / 菜单补丁/ HLE 导入 / 标题与存档 ID（`NPHB00633`）/ DLC 目录 / 安装器。
- 游戏内仅可读亚洲版存档；主线繁体中文文本+日语配音；DLC繁体中文+日语配音（官方自带，无需 DLC Undub）。
- DLC：6 个序章（Zero / One / Two / Three / Four / Five 的序章）、官方「服装配色变更 Costume Color Change」包均可安装；DLC 序章自带日语配音（无需 DLC Undub）。

### 中文界面

- **游戏内文本/字幕：官方繁体中文。** Settings → 游戏语言（Language）只保留 **繁體中文** 一项（`DOD3_LANGUAGE = zh-t`；繁體 = `zh-t`，简体 = `zh-s`）。亚洲版 1.02 只带这一份中文文本（`COALESCED_CHN.BIN`），所以游戏文本固定为繁体中文；旧配置里的 `zh-s` 等其他写法也同样显示这份繁体文本。
- **启动器与安装向导界面：简体中文**（`lang/zh.po` 1209/1209；`DOD3_UI_LANGUAGE = zh`，默认）。界面语言在 Settings → 启动器语言（Launcher Language）里设置，与游戏文本语言互不影响。
- 奖杯名为官方繁体中文。
- 首次运行默认即中文：`dod3.default.ini` 里 `DOD3_UI_LANGUAGE = zh`、`DOD3_LANGUAGE = zh-t`、`DOD3_FPS = 60`；画面默认 **无边框**（`RSX_DISPLAY = borderless`）、渲染 1920×1080（`RSX_SCALE = 1.5`）、窗口/输出 1920×1080（`RSX_WINDOW = 1920x1080`）、升采样关闭（不设 `RSX_UPSCALE`）、锐化关闭（`RSX_UPSCALE_SHARPNESS = 0`）。

### 安装器 / DLC
- 102 的 DLC 与模组落点修到 `game/NPHB00633/USRDIR/...`；支持官方 DLC `.pkg`、`ALL_DLC` 合集包（debug/自制包，安装为模组，名 “DRAG-ON DRAGOON 3 DOWNLOAD DATA”）、DLC Undub 模组文件夹。
- **亚洲版 DLC 序章自带日语配音，不需要 DLC Undub（也不需要任何语音包 DLC）**：实测把 `DLC_JPV`/UNDUB 完全移除后，序章仍是日语配音（`ADDSCENARIO0000x` 内自带 `VO_*` 语音文件）。安装器仍支持 DLC Undub 文件夹（可选，非必需，会自动建 `DLC_JPV/UNDUB`）；102 的 DLC 页不列 “Japanese Voice Pack”。
- 通过模组安装的 DLC 目录（如 `ALL_DLC` 合集带来的 `ADDSCENARIO00000–00005`）也计入“已装 DLC”。
- 安装向导「游戏文件」页的 **Add Folder…** 只用于含 `PS3_GAME` 的光盘文件夹；`.pkg` 用 **Add Files…**；Undub 等模组文件夹在 **模组（Mods）** 页用 **Add Folder…**。

## 下载包内容

```
dod3.exe            移植程序（启动器 + 游戏运行时）
SDL3.dll  z.dll     依赖库
shaders/            着色器
gamecontrollerdb.txt  手柄映射库
photomode_logo.png  recomplauncher.json
dod3.default.ini    默认设置（首次运行生成 dod3.ini）
README-zh.txt       简短中文说明
RELEASE_NOTES.md    本文件
LICENSE.txt  THIRD_PARTY_NOTICES.md
```

发布包只有上面这些程序与说明文件，不含游戏本体、DLC、语音和存档；这些会在你用安装向导导入自己的游戏包之后生成。请解压到有写入权限的普通文件夹（不要放 Program Files）。

## 自备

1. **Drakengard 3 亚洲版本体**：PSN 包 `HP0082-NPHB00633_00-DOD3MAINGAME0000`（或解密的 .iso / 含 `PS3_GAME` 的光盘文件夹，BCAS20311）。
2. **1.02 更新包**：`HP0082-BCAS20311_00-DOD3PATCH0000000-A0102-V0101-PE.pkg`。
3. **DLC**（自选）：
   - 官方 DLC 包（如「服装配色变更 Costume Color Change」等）→ 在向导/启动器的 **DLC** 页添加；
   - `ALL_DLC` 合集包（`HP0082-NPHB00633_00_Drag_On_Dragoon_3_ALL_DLC.pkg` 或同内容的 debug 包，标题 “DRAG-ON DRAGOON 3 DOWNLOAD DATA”，）；
   - **DLC Undub** 模组（作者 Canzah、Slow；原型版 0.707；含 `GAME` 与 `ISO` 的文件夹）→ **亚洲版不需要**（序章 DLC 自带日语配音）；安装器仍可添加，属可选兼容。

## 安装步骤

1. 解压发布包到可写目录，运行 `dod3.exe`。
2. 安装向导：
   - **Game Files**：Add Files 添加亚洲版本体（.pkg，或解密的 .iso）；Add Files 添加 1.02 更新包；
   - **DLC**（可选）：Add DLC Packages 添加你拥有的官方 DLC 包；
   - **Mods**（可选）：Add Files 添加 `ALL_DLC` 合集包（DLC Undub 非必需，可省略）；
   - 点 Install，等待完成。
3. 完成后在启动器点 **Play**。之后还可在启动器的 DLC / Mods 页面继续添加。

**存档**：亚洲版存档放在 `gamedata/dev_hdd0/home/00000001/savedata/NPHB00633-SAVE`，首次运行游戏会自动建好目录。

## 已验证

- 启动、标题、菜单、新游戏流程、AutoSave；中文文本 + 日语配音 + 正常读图/进入战斗；存档（亚洲版）读写正常。
- 战斗、歌姬模式、道具、跳跃/闪避/锁定；DLC 6 序章、服装配色、BGM 在对应菜单出现/正常；DLC 序章日语配音（官方自带）正常。
- 安装器：本体 pkg + 1.02 更新 pkg、官方 Costume 包、`ALL_DLC` 合集包、Undub 文件夹均实测安装成功；**完全移除 Undub 与语音包 DLC** 后，本体与序章仍均为日语（实测）。

## 已知问题 / 限制

- **手柄（Xbox 配列）：战斗前固定视角的「交談」提示显示 Ⓐ，实际要按 B（○）才会交谈。** 标题/菜单确认与对话推进用 A 正常，战斗中 A 跳跃 / B 防御也正常。原因：交谈动作在游戏 native 代码里写死为 ○，而提示图标按系统“进入键”设置绘制；修正需改 native 代码，暂缓（记为已知限制）。`DOD3_PAD_*` 重映射作用于整个游戏输入与提示图标，在启动器手柄面板交换 Cross/Circle 会连战斗 A/B 一起换。
- **两个光照环境更新例程**（`UpdateStaticEnvironment` / `TickLightEnvironment`）仍走 lifted（原版代码翻译）路径，而不是 native C++ 重写版。这是有意的：native 重写算出的动态光方向与 102 原版不一致（已数值对比确认），因此保留与主机版行为一致的 lifted 版本；预期无画面/玩法差异，只是一个小性能项未做。
- 美版（US）创建的存档复制成 `NPHB00633-SAVE` 后可以被读取，但可能出现英文文本 / “正在进行语言变更处理”提示；建议使用亚洲版存档。
- 极少数 `.pkg` 的加密（EDAT/RIF）边界情况未全部测试；常见包（本体/更新/官方 DLC/合集/Undub）均已实测。
- 已对齐上游 0.8.12：上游 0.8.12 仅为翻译文件更新，本分支只对应亚洲中文版，故视为对齐。

## 权利声明 / 无游戏数据

**本仓库和发布包中不包含任何游戏数据**（贴图、模型、声音、文本、影片均无）。你需要自备 Drakengard 3 亚洲版副本、1.02 更新包，以及你自己拥有的 DLC；安装器会用它们完成安装。发布包中属于游戏的部分只有程序代码（移植后的游戏程序代码）与已翻译、编译的着色器（`shaders/dxbc`，仓库中同样包含）。DLC 文件与日语语音数据不会放进本仓库或发布包。

## 许可与致谢（Credits）

以下上游（dod3-recomp）的贡献者与项目一并致谢；详细许可文本见 `THIRD_PARTY_NOTICES.md` 与启动器的 Credits 面板。

- **Drakengard 3 Recompiled-zh** — 中文化及亚洲版 1.02（BCAS20311 / NPHB00633）移植。
- **上游 Drakengard 3 Recompiled** — **soyjxck** 与 **dod3-recomp 的贡献者们**（MIT）；本移植基于其 v0.8.12-alpha。
- **ps3recomp** — **Ned Heller / sp00nznet**：重编译器、运行时与 PS3 库实现（MIT）；本移植对它的改动在 `soyjxck/ps3recomp` fork。
- **RPCS3** — 许多 PS3 行为的参考、两项技术的来源（写监视纹理内存、暂停时钟），以及 60 fps 以上修复与 Final Song Auto-Play 补丁（后者由 **bucanero** 所作）。
- **XenonRecomp** 与 **Unleashed Recompiled** — 重编译移植与安装器的范本。
- **King Kong Recompiled** — 启动器更新器的思路。
- **Mihawk-99** 的 PS5_Vulkan、PS5_Mesa、PS5_PayloadSDK（含 **John Törnblom** 的 ps5-payload-dev SDK）— PS5 版工具链与启动代码。
- **Luma 的 Unreal Engine 3 移植** — HDR 调色方式；**dieg-go** — 自由相机与拍照模式（PR #46）。
- 超分辨率：**NVIDIA DLSS**、**AMD FidelityFX Super Resolution**、**Intel XeSS**（各自许可）。
- **RecompLauncher** 与 **Recomp Achievements**（elripalda）；**SDL_GameControllerDB** 社区；**Dear ImGui**（Omar Cornut）；**Inter**（Rasmus Andersson）。
- **模组作者**：DLC Undub — **Canzah、Slow**（原型版 0.707）；西班牙语翻译 — **Traducciones Vacuno（TraduSquare）**。
- 其它：Dear ImGui、Inter、SDL3、zlib、rcheevos 等（见启动器 Credits 面板与 `THIRD_PARTY_NOTICES.md`）。
- 本分支同样以 MIT 许可发布；原始版权声明见 `LICENSE.txt`。
---
---

# English

- Game version: **Asian release v1.02** (disc **BCAS20311** / PSN **NPHB00633**)
- Release file: `Drakengard3-Recompiled-zh-0.8.12-win64.zip` (about 134 MB, **contains no game assets, including but not limited to the game itself, textures, models, sound, CG, text, etc.**)
- System: Windows 10/11 x86-64 (the same environment requirements as upstream dod3-recomp)

## What this is

- Run *Drakengard 3* Asian version Ver.1.02 natively on Windows from the Asian game files: launcher, graphics/system settings, DLC chapters, DLC Japanese voices (built in), a Chinese launcher (`lang/zh.po`) and Chinese text (the official Traditional Chinese text from the 1.02 update and DLC).
- This repository and the release contain **no game data** (no textures, models, sound, text, movies, DLC files or Japanese voice data).

## What's new in this build (Drakengard 3 Recompiled-zh 0.8.12-alpha)

### Asian 1.02 port
- 101 → 102 address mapping; 102 PPU/SPU lift (`recompiled_asia102`, `spu/`); CMake / `eboot.h` / patches / menu patches / HLE imports / title and save ID (`NPHB00633`) / DLC folders / installer adapted.
- In game only Asian saves can be read; the main story has Traditional Chinese text + Japanese voices; DLC has Traditional Chinese + Japanese voices.
- DLC: the six prologue chapters (Zero / One / Two / Three / Four / Five) and the official "Costume Color Change" package can be installed; DLC prologues have Japanese voices natively (no DLC Undub needed).

### Chinese interface

- **In-game text and subtitles: the official Traditional Chinese text.** Settings → Language (the game text) offers only **繁體中文** (`DOD3_LANGUAGE = zh-t`; Traditional = `zh-t`, Simplified = `zh-s`). The Asian 1.02 release ships only this one Chinese text (`COALESCED_CHN.BIN`), so the game text is fixed to it; old configs with `zh-s` or other values show the same Traditional text.
- **Launcher and setup interface: Simplified Chinese** (`lang/zh.po` 1209/1209; `DOD3_UI_LANGUAGE = zh`, the default). The interface language is set under Settings → Launcher Language and is independent of the game text language.
- Trophy names are the official Traditional Chinese.
- Chinese is the default on first run: `dod3.default.ini` sets `DOD3_UI_LANGUAGE = zh`, `DOD3_LANGUAGE = zh-t`, `DOD3_FPS = 60`; the picture defaults to **borderless** (`RSX_DISPLAY = borderless`), 1920×1080 internal rendering (`RSX_SCALE = 1.5`), 1920×1080 window/output (`RSX_WINDOW = 1920x1080`), upscaling off (no `RSX_UPSCALE`) and sharpening off (`RSX_UPSCALE_SHARPNESS = 0`).

### Installer / DLC
- 102 DLC and mod destinations fixed to `game/NPHB00633/USRDIR/...`; supports official DLC `.pkg`, the `ALL_DLC` bundle (a debug/homebrew package installed as a mod, titled "DRAG-ON DRAGOON 3 DOWNLOAD DATA") and the DLC Undub mod folder.
- **The Asian DLC prologues already have Japanese voices natively — no DLC Undub (and no voice pack DLC) is needed**: tested with `DLC_JPV`/UNDUB removed completely, the prologues were still in Japanese (the `ADDSCENARIO0000x` folders carry their own `VO_*` voice files). The setup still accepts the optional DLC Undub folder (not required; it creates the `DLC_JPV/UNDUB` layout itself); the 102 DLC page does not list "Japanese Voice Pack".
- DLC folders installed via a mod (e.g. `ADDSCENARIO00000–00005` brought by the `ALL_DLC` bundle) also count as installed DLC.
- On the setup wizard's **Game Files** page **Add Folder…** is only for a disc folder holding `PS3_GAME`; `.pkg` files use **Add Files…**; mod folders such as the Undub use **Add Folder…** on the **Mods** page.

## Contents of the download

```
dod3.exe            the port (launcher + game runtime)
SDL3.dll  z.dll     libraries
shaders/            shaders
gamecontrollerdb.txt  controller mappings
photomode_logo.png  recomplauncher.json
dod3.default.ini    default settings (copied to dod3.ini on first run)
README-zh.txt       short Chinese readme
RELEASE_NOTES.md    this file
LICENSE.txt  THIRD_PARTY_NOTICES.md
```

The release contains only the programs and documentation files listed above; it does not include the game data, DLC, voice data or saves — those are generated after you import your own game packages with the setup. Please unzip to an ordinary folder you have write access to (not `Program Files`).

## What to bring

1. **Drakengard 3 Asian base game**: PSN package `HP0082-NPHB00633_00-DOD3MAINGAME0000` (or a decrypted .iso / a disc folder holding `PS3_GAME`, BCAS20311).
2. **1.02 update package**: `HP0082-BCAS20311_00-DOD3PATCH0000000-A0102-V0101-PE.pkg`.
3. **DLC** (optional):
   - official DLC packages (e.g. "Costume Color Change") → add them on the **DLC** page of the wizard / launcher;
   - the `ALL_DLC` bundle (`HP0082-NPHB00633_00_Drag_On_Dragoon_3_ALL_DLC.pkg` or a debug package with the same content, titled "DRAG-ON DRAGOON 3 DOWNLOAD DATA");
   - the **DLC Undub** mod (by Canzah and Slow; prototype 0.707; the folder holding `GAME` and `ISO`) → **not needed on the Asian release** (its DLC prologues have Japanese voices natively); the setup still accepts it as optional compatibility.

## How to install

1. Unzip the release to a writable folder and run `dod3.exe`.
2. In the setup wizard:
   - **Game Files**: Add Files for the Asian base game (a .pkg or a decrypted .iso); Add Files for the 1.02 update package;
   - **DLC** (optional): Add DLC Packages for the official DLC packages you own;
   - **Mods** (optional): Add Files for the `ALL_DLC` bundle (DLC Undub is not needed and can be skipped);
   - press Install and wait for it to finish.
3. Press **Play** in the launcher when it is done. More DLC / mods can be added later from the launcher's DLC / Mods pages.

**Saves**: an Asian save lives in `gamedata/dev_hdd0/home/00000001/savedata/NPHB00633-SAVE`; the folder is created on the game's first run.

## Verified

- Start-up, title, menus, new game, AutoSave; Chinese text + Japanese voices + normal loading/entering battles; Asian saves read and written correctly.
- Battles, Intoner mode, items, jump/dodge/lock-on; the 6 DLC prologues, costume colours and BGM show up and work in their menus; Japanese voices in DLC prologues (built into the Asian DLC) work.
- Installer: the base-game pkg + 1.02 update pkg, the official Costume package, the `ALL_DLC` bundle and the Undub folder were all installed successfully in tests; with **Undub and any voice pack DLC completely removed**, both the main story and the prologues were still in Japanese (tested).

## Known issues / limitations

- **Gamepad (Xbox layout): in the fixed-camera scene before some battles the "Talk" prompt shows Ⓐ, but talking actually needs B (Circle).** Confirm in titles/menus and advancing dialogue use A normally; in battle A jumps / B defends normally. The talk action is hard-coded to Circle in the game's native code while the prompt icon follows the console's "enter button" setting; fixing it needs a native patch and is deferred (recorded as a known limitation). The `DOD3_PAD_*` remaps apply to the whole game input and prompt icons — swapping Cross/Circle in the launcher's controller panel swaps the battle A/B actions too.
- **Two light-environment update routines** (`UpdateStaticEnvironment` / `TickLightEnvironment`) still run the lifted (translated original-code) path instead of the native C++ rewrite. This is deliberate: the native rewrite produced a different dynamic-light direction than the 102 original (checked numerically), so the lifted version, which behaves identically to the console release, is kept; no visual or gameplay difference is expected, it is only a small performance item left open.
- A save created by the US release can be read after renaming it to `NPHB00633-SAVE`, but may show English text / a "language change processing" prompt; an Asian save is recommended.
- Rare EDAT/RIF encryption edge cases for `.pkg` files were not exhaustively tested; the common packages (base game, update, official DLC, the bundle, Undub) were all tested.
- Aligned with upstream 0.8.12: upstream 0.8.12 only updated translation files, and this branch targets the Asian Chinese release only.

## Licence / no game data

**This repository and its releases contain no game data** (no textures, models, sound, text or movies). You need your own copy of Drakengard 3 (Asian release), the 1.02 update package and the DLC you own; the installer uses them. The only game-derived parts of a release are program code (the port of the game's program code) and translated, compiled shaders (`shaders/dxbc`, also in the repository). DLC files and Japanese voice data are not part of this repository or any release.

## Credits

The upstream (dod3-recomp) contributors and projects are credited here too; full licence texts are in `THIRD_PARTY_NOTICES.md` and the launcher's Credits panel.

- **Drakengard 3 Recompiled-zh** — Chinese localization and the Asian 1.02 (BCAS20311 / NPHB00633) port.
- **Upstream Drakengard 3 Recompiled** — **soyjxck** and **the dod3-recomp contributors** (MIT); this port is based on v0.8.12-alpha.
- **ps3recomp** — **Ned Heller / sp00nznet**: the recompiler, the runtime and the PS3 library implementations (MIT); this port's changes to it live in the `soyjxck/ps3recomp` fork.
- **RPCS3** — the reference for much of the PS3's behaviour, the source of two techniques used here (write-watched texture memory, a guest clock that stops while paused), and the home of the game patches this port's fixes above 60 fps and its Final Song Auto-Play follow (the latter by **bucanero**).
- **XenonRecomp** and **Unleashed Recompiled** — the model for a recompiled port, and for its installer.
- **King Kong Recompiled** — the approach of the launcher's updater.
- **Mihawk-99**'s PS5_Vulkan, PS5_Mesa and PS5_PayloadSDK (a fork of **John Törnblom**'s ps5-payload-dev SDK) — the toolchain, Vulkan driver and start-up code of the PlayStation 5 title.
- **Luma's Unreal Engine 3 ports** — the way the HDR picture is graded; **dieg-go** — the free camera and photo mode (PR #46).
- Upscalers: **NVIDIA DLSS**, **AMD FidelityFX Super Resolution**, **Intel XeSS** (under their own licences).
- **RecompLauncher** and **Recomp Achievements** (elripalda); the **SDL_GameControllerDB** community; **Dear ImGui** (Omar Cornut); **Inter** (Rasmus Andersson).
- **Mod authors**: DLC Undub — **Canzah and Slow** (prototype 0.707); Spanish translation — **Traducciones Vacuno (TraduSquare)**.
- Others: Dear ImGui, Inter, SDL3, zlib, rcheevos and more (see the launcher's Credits panel and `THIRD_PARTY_NOTICES.md`).
- This fork is released under the same MIT licence; the original copyright notice is in `LICENSE.txt`.
