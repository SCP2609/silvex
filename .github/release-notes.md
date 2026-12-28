# Silvex 2.5.1

A small update to 2.5.0.

## New in 2.5.1

- **Save files end in .svx.** Saves you send or keep now have a short ending of their own. Older `.silvex` files still open.
- **Clearer names.** The controls page and the settings use plainer names for controllers and button pictures.

## New features in 2.5

- **Fine detail.** Thin lines and textures that MetalFX leaves soft come back. It is on by itself, and you can change it while you play.
- **New Automatic settings for a MacBook Air M5.** A 720p picture with 2x frame generation, richer plants and light, and no background blur or dark corners. Other Macs keep their settings, and so do games where you chose your own.
- **Best picture.** A new set for a MacBook Air M5: the finest picture the game can render, a longer view and steadier light, aiming at 40 frames a second on screen. It is the warmest set, and we have not measured it in a game yet.
- **HDR.** The game's own HDR picture, now also with 3x and 4x frame generation. It is a new switch, off by default, and not tested in a game yet. A MacBook Air's own screen has only a little room for HDR, and none at full brightness.
- **Quicker 3x and 2x.** With 3x, a real frame is now shown at once, as with 4x, and no picture is made that your screen has no time to show. 2x can do the same: turn on **Quick response**. It is off there because the usual way gives cleaner edges.
- **Cleaner made frames while you move.** Dark doors, fences and posts no longer leave black pieces behind, and what they uncover is filled in better. They are also as sharp as the real frames, so the picture no longer switches between sharp and soft.
- **Lighter ray tracing.** With **Hardware ray tracing** on, an M5 gets the game's shapes ready with less work. A small part of a frame, and not measured in a game yet.
- **A smaller download.** The engine inside is about a fifth smaller. Only data for programmers was left out, no part of the engine.
- **Clearer help after a crash.** Silvex now compares your game folder with the game's own list of files and tells you if some are missing or damaged. **Copy Details** keeps the crash itself.
- **New window names.** The launcher is **Silvex**, and the game window and its Dock icon are **Silvex Launcher**.
- **The Silvex Engine is open source.** Its full source is now in the [engine branch](https://github.com/zidhuship/silvex/tree/engine).
- **Everything from 2.4:** a choice of upscalers, Steady 40, quicker controls with made frames on, saves you can send, mods and controllers.

Your games, saves and settings stay. [What each setting does](https://github.com/zidhuship/silvex/blob/main/docs/guide.md) and [the exact values and measurements](https://github.com/zidhuship/silvex/blob/main/docs/performance.md#best-picture).

## Install or update

1. Quit Silvex and your game. Open **Silvex.dmg** and drag **Silvex** onto **Applications**.
2. The app is signed ad hoc, and Apple has not notarized it, so macOS blocks it the first time. If you downloaded it from this page and want to go on, open **System Settings → Privacy & Security** and choose **Open Anyway**.
3. In Silvex, open **Setup** and update the engine. Fine detail and HDR with 3x and 4x need the new one.

New here? You also need Apple's free Game Porting Toolkit and your own copy of a compatible game. The [setup guide](https://github.com/zidhuship/silvex#set-up) shows every step. The included engine needs macOS 26.4 or later and an Apple silicon Mac.

## Source code

You do not need it to play. `engine-1.3-29-source.tar.gz` is the complete source of the Silvex Engine, our own engine, with its Wine patches. The Wine and library sources the patches apply to are in the [1.2 release](https://github.com/zidhuship/silvex/releases/tag/v1.2). No game files are included.
