# Drakengard 3 Recompiled-zh — Release notes (draft for GitHub Release)

> Draft for the GitHub release page / README section. Review before publishing.

## Drakengard 3 Recompiled-zh

A Windows port of **Drakengard 3 (Asian release, v1.02 — BCAS20311 disc / NPHB00633 PSN)** with a
Simplified Chinese interface and text. Based on [dod3-recomp](https://github.com/soyjxck/dod3-recomp)
(v0.8.11-alpha, MIT) by soyjxck and contributors.

### What this is

- Native Windows (x86-64) port of the PS3 game running from **your own** copy of the Asian 1.02 release.
- Launcher, graphics/system settings, 799 native decompiled bodies, Chinese UI (`lang/zh.po`), official
  Traditional-Chinese trophy names from the disc, 102 menu patch, and the DLC / DLC Japanese voice (DLC Undub) paths.
- Launcher tweaks: GitHub / Ko-fi footer links removed, frame-rate limit is a fixed list
  (30 / 60 / 90 / 120 / 144 / 240 / Unlimited), Language row adds 简体中文 / 繁體中文, alive notifications removed (final build).

### Licence / no game data

**None of the game's data is in this repository or in a release: no textures, models, sound, text or movies.**
You need your own copy of Drakengard 3: the Asian release (disc BCAS20311 or PSN NPHB00633), the game's
1.02 update (HP0082-BCAS20311_00-DOD3PATCH0000000-A0102-V0101), and whatever DLC you own. The installer
takes them from there. What a release does carry of the game is its program code (the port running the
translated/recompiled game code), and its shaders, translated and compiled (`shaders/dxbc`, which is in the
repository too). DLC files and the Japanese voice data are **not** shipped in this repository or in a release.

本仓库和发布包中**不包含任何游戏数据**（贴图、模型、声音、文本、影片均无）。你需要自备 Drakengard 3 的
亚洲版游戏副本（光盘 BCAS20311 或 PSN 版 NPHB00633）、1.02 更新包，以及你自己拥有的 DLC；安装器会用它们完成安装。
发布包中属于游戏的部分只有程序代码（移植后的游戏程序代码）与已翻译、编译的着色器（`shaders/dxbc`，
仓库中同样包含）。DLC 文件与日语语音数据不会放进本仓库或发布包。

### Installing

1. Download the release (launcher + runtime only; no game data).
2. Run `dod3.exe` and follow the setup: point it at your own packages
   (Asian game package, 1.02 update package, DLC packages you own; optional DLC Undub mod).
3. Or, for a local complete folder with game data + DLC + Japanese voice (not for redistribution), use the
   local build's `out/package/Drakengard3-Asia102`.

### Notes

- Chinese text uses `DOD3_LANGUAGE = zh-s` in `dod3.ini` (`zh-t` is treated as INT/English by the game).
- A US-created save can be read after copying it to `NPHB00633-SAVE`, but the game may show English text /
  a "language change processing" prompt; use an Asian-version save for the intended experience.
- Known open items are tracked in `ASIA102_PLAN.md` / `HANDOFF.md`.

### Known issues / 已知问题

- **Controller: the field "Talk" prompt shows the wrong button (Xbox layout).** In the fixed-camera scenes before some
  battles, the prompt reads "Ⓐ 交談 / Talk" but talking actually triggers with **B** (Circle). Menus/title confirm and
  dialogue advance use **A**, and in battle **A** jumps / **B** defends normally. The talk action is hard-coded to Circle
  in the game's native code while the prompt icon follows the console's "enter button" setting; fixing it needs a native
  patch and is deferred (recorded as a known limitation).
  中文：用手柄（Xbox 配列）时，部分战斗前固定视角的「交談」提示显示的是 Ⓐ，但实际要按 **B**（○）才会交谈；
  标题/菜单确认与对话推进用 **A** 正常，战斗中 A 跳跃 / B 防御也正常。原因：游戏的交谈动作在 native 里写死为 ○，
  而提示图标按系统的“进入键”设置绘制；修正需改 native 代码，暂缓（记为已知限制）。
- `DOD3_PAD_*` remapping (launcher → controller panel) applies to the whole game input and prompt icons; swapping
  Cross/Circle there will also swap the battle A/B actions.
- The DLC Undub mod installs directly on the Asian release: **no Japanese Voice Pack DLC is needed** (the Asian base already has
  Japanese voices; the Undub carries its own Japanese audio for the DLC chapters). Earlier builds asked for the US "Japanese Voice
  Pack" package before allowing the Undub — that prerequisite has been removed for the 102 port.
  中文：DLC Undub 补丁可直接在亚洲版上安装：**不需要任何日语语音包 DLC**（亚洲版本体自带日语配音，Undub 自带序章 DLC 的日语语音）。
  之前的版本在装 Undub 前会要求美版 “Japanese Voice Pack” 包——这项前置条件已针对 102 移除。
- **Two light-environment update routines still run the lifted (original-code) path**, not the native C++ rewrite
  (`UpdateStaticEnvironment` / `TickLightEnvironment`). This is deliberate: the native rewrite produced a different
  dynamic-light direction than the 102 original (checked numerically), so the port keeps the lifted version, which behaves
  identically to the console release. No visual or gameplay difference is expected; it is only a small performance item left open.
  中文：光照环境更新的两个例程仍走 lifted（原版代码翻译）路径，而不是 native C++ 重写版（`UpdateStaticEnvironment` / `TickLightEnvironment`）。
  这是有意的：native 重写算出的动态光方向与 102 原版不一致（已用数值对比确认），因此保留 lifted 版本，行为与主机版完全一致；
  预期无画面/玩法差异，只是一个小性能项未做。
- Other known open items are tracked in `ASIA102_PLAN.md` / `HANDOFF.md`.

### Credits

- **Drakengard 3 Recompiled-zh** — Chinese localization and the Asian 1.02 (BCAS20311 / NPHB00633) port.
- **Drakengard 3 Recompiled** — soyjxck and the dod3-recomp contributors (MIT).
- **ps3recomp** — Ned Heller / sp00nznet (MIT).
- Dear ImGui, Inter, SDL3, zlib, rcheevos, and the other projects listed in the launcher's Credits panel
  and `THIRD_PARTY_NOTICES.md`.
