# Silvex 2.5.0

This version is about the picture.

- **Fine detail.** Thin lines and textures that MetalFX leaves soft come back. It is on by itself, and you can change it while you play.
- **Best picture.** A new set for a MacBook Air M5: the finest picture the game can render, a longer view and steadier light, aiming at 40 frames a second on screen. It is the warmest set, and we have not measured it in a game yet.
- **HDR.** The game's own HDR picture, now also with 3x and 4x frame generation. It is a new switch, off by default, and not tested in a game yet. A MacBook Air's own screen has only a little room for HDR, and none at full brightness.
- **Quicker 3x and 2x.** With 3x, a real frame is now shown at once, as with 4x, and no picture is made that your screen has no time to show. 2x can do the same: turn on **Quick response**. It is off there because the usual way gives cleaner edges.
- **Cleaner made frames while you move.** Dark doors, fences and posts no longer leave black pieces behind, and what they uncover is filled in better. They are also as sharp as the real frames, so the picture no longer switches between sharp and soft.
- **Lighter ray tracing.** With **Hardware ray tracing** on, an M5 gets the game's shapes ready with less work. By [Texasforever48](https://github.com/Texasforever48). A small part of a frame, and not measured in a game yet.
- **Everything from 2.4:** a choice of upscalers, Steady 40, quicker controls with made frames on, saves you can send, mods and controllers.

Your games, saves and settings stay. [What each setting does](https://github.com/zidhuship/silvex/blob/main/docs/guide.md) and [the exact values and measurements](https://github.com/zidhuship/silvex/blob/main/docs/performance.md#best-picture).

## Install or update

1. Quit Silvex and your game. Open **Silvex.dmg** and drag **Silvex** onto **Applications**.
2. Apple has not notarized Silvex, so macOS blocks it the first time. If you downloaded it from this page and want to go on, open **System Settings → Privacy & Security** and choose **Open Anyway**.
3. In Silvex, open **Setup** and update the engine. Fine detail and HDR with 3x and 4x need the new one.

New here? You also need Apple's free Game Porting Toolkit and your own copy of a compatible game. The [setup guide](https://github.com/zidhuship/silvex#set-up) shows every step. The included engine needs macOS 26.4 or later and an Apple silicon Mac.

## Source code

You do not need it to play. `engine-1.3-26-source.tar.gz` is the source of the engine, with its Wine patches. The Wine and library sources the patches apply to are in the [1.2 release](https://github.com/zidhuship/silvex/releases/tag/v1.2). No game files are included.
