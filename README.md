<div align="center">

<img src="docs/images/icon.png" alt="Drakengard 3 Recompiled icon" width="112">

# Drakengard 3 Recompiled-zh

**《龙背上的骑兵3》亚洲版 1.02 的 Windows 原生移植 —— 简体中文界面与文本**

</div>

本分支（fork）基于 [soyjxck/dod3-recomp](https://github.com/soyjxck/dod3-recomp) v0.8.11-alpha（MIT 许可），
针对 **亚洲版 1.02（光盘 BCAS20311 / PSN NPHB00633）** 做了移植，并把启动器、安装向导与界面中文化。

- 完整发布说明、已知问题、许可与致谢：**[RELEASE_NOTES.md](RELEASE_NOTES.md)**
- 下载：本仓库的 Releases 页面 → `Drakengard3-Recompiled-zh-0.8.11-win64.zip`（约 134 MB，**不含任何游戏数据**）
- 平台：Windows 10/11 x86-64

> 本仓库与发布包**不包含任何游戏数据**（贴图、模型、声音、文本、影片、DLC、语音都没有）。你需要自备游戏副本，见下文。

## 特点

- **亚洲版 1.02 移植**：101 → 102 地址映射、102 的 PPU/SPU lift、约 799 个反编译 native 函数、菜单补丁、标题/存档 ID（`NPHB00633`）、DLC 路径与安装器。
- **中文**：启动器、安装向导、提示信息中文化（`lang/zh.po` 1208/1208）；游戏文本固定为简体中文（`DOD3_LANGUAGE = zh-s`，读取 `COALESCED_CHN.BIN`）；奖杯名为官方繁体中文；首次运行默认中文。
- **DLC**：6 个序章（Zero / One / Two / Three / Four / Five）、3 首 BGM、10 套服装配色、官方「服装配色变更 Costume Color Change」包；`ALL_DLC` 合集包（作为模组安装，DLC 页 6 个序章会亮绿）；**DLC Undub** 让序章使用日语配音（不需要任何语音包 DLC）。
- **启动器**：修复失焦后“未响应”；去掉 GitHub/Ko-Fi 页脚；帧率上限固定列表（30/60/90/120/144/240/Unlimited）；Language 行加简体中文；界面中不再残留美版版号/字样。
- 仅 **Windows x86-64**（本分支不提供 macOS / Linux / Android / PS5 版本）。

## 你需要自备

1. **Drakengard 3 亚洲版本体**：PSN 包 `HP0082-NPHB00633_00-DOD3MAINGAME0000`（或解密后的 .iso / 含 `PS3_GAME` 的光盘文件夹，BCAS20311）。
2. **1.02 更新包**：`HP0082-BCAS20311_00-DOD3PATCH0000000-A0102-V0101-PE.pkg`。
3. **你想装的 DLC**（可选）：
   - 官方 DLC 包（如“服装配色变更”）→ 在安装向导/启动器的 **DLC** 页添加；
   - `ALL_DLC` 合集包（标题 “DRAG-ON DRAGOON 3 DOWNLOAD DATA”，含 6 序章 + 3 BGM + 10 服装配色）→ 在 **模组（Mods）** 页用 Add Files 添加；
   - **DLC Undub** 模组（作者 Canzah、Slow；含 `GAME` 与 `ISO` 的文件夹）→ 在 **模组** 页用 **Add Folder…** 添加，让 DLC 序章获得日语配音。

## 安装

1. 解压发布包到可写目录（不要放进 `Program Files`），运行 `dod3.exe`。
2. 安装向导：
   - **Game Files**：Add Files 添加亚洲版本体（.pkg 或解密 .iso）；Add Files 添加 1.02 更新包；
   - **DLC**（可选）：Add DLC Packages 添加官方 DLC 包；
   - **Mods**（可选）：Add Files 添加 `ALL_DLC` 合集包；Add Folder 添加 DLC Undub 文件夹；
   - 点 **Install**，等完成。
3. 完成后在启动器点 **Play**。之后还可以在启动器的 DLC / Mods 页继续添加。

> 「游戏文件」页的 **Add Folder…** 只用于含 `PS3_GAME` 的光盘文件夹；`.pkg` 用 **Add Files…**；Undub 等模组文件夹在「模组」页用 **Add Folder…**。

**存档**：`gamedata/dev_hdd0/home/00000001/savedata/NPHB00633-SAVE`（首次运行游戏会自动建好目录）。建议使用亚洲版存档。

**默认设置**（`dod3.default.ini`，首次运行复制成 `dod3.ini`）：`DOD3_UI_LANGUAGE = zh`、`DOD3_LANGUAGE = zh-s`、`DOD3_FPS = 60`、`RSX_SCALE = 1.5`、`RSX_WINDOW = 1920x1080`。

## 已知问题（详见 [RELEASE_NOTES.md](RELEASE_NOTES.md)）

- 手柄（Xbox 配列）：战斗前固定视角的「交談」提示显示 Ⓐ，实际要按 **B**（○）才会交谈；其余（标题/菜单确认、对话推进 A，战斗 A 跳 / B 防，X/Y、肩键、摇杆、十字键）正常。
- 两个光照环境更新例程（`UpdateStaticEnvironment` / `TickLightEnvironment`）仍走 lifted 原版代码路径（与 102 原版行为一致；native 重写与 102 不一致，未启用）。
- 极少数 `.pkg` 的 EDAT/RIF 加密边界情况未全部测试。
- 未对齐上游 0.8.12（本分支基于 0.8.11-alpha）。

## 从源码构建

本分支面向 Windows x64，构建前需要生成 102 的 lift 与 decomp 体（`recompiled_asia102`、`decomp_asia102` 等为生成物，不在仓库内）。
整体流程与上游相同，见上游的 [Building](https://github.com/soyjxck/dod3-recomp#building)；上游仓库与本仓库的 `CMakeLists.txt` 已含 102 目标的适配。

## 致谢

- **上游 Drakengard 3 Recompiled** — [soyjxck](https://github.com/soyjxck/dod3-recomp) 与贡献者们（MIT）
- **ps3recomp** — Ned Heller / sp00nznet（MIT）
- **RPCS3**、**XenonRecomp / Unleashed Recompiled**、**King Kong Recompiled**、**Mihawk-99**、**Luma**、**dieg-go**、**bucanero** 等（以及 DLSS / FSR / XeSS 等第三方，详见 [RELEASE_NOTES.md](RELEASE_NOTES.md) 的 Credits 与 `THIRD_PARTY_NOTICES.md`）
- **DLC Undub** — Canzah、Slow（原型版 0.707）
- Dear ImGui、Inter、SDL3、zlib、rcheevos 等

完整清单与许可说明见 [RELEASE_NOTES.md](RELEASE_NOTES.md)。

## 许可与声明

- 本分支以 **MIT** 许可发布；原始版权声明见 [LICENSE.txt](LICENSE.txt)（Copyright (c) 2026 soyjxck and the dod3-recomp contributors）。
- 本项目与 Square Enix、Access Games、Sony Interactive Entertainment 无关联，也未获其认可。
