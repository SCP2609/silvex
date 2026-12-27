# Silvex 2.4.0

**Saves you can send.** The new Saves page writes your progress to one `.silvex` file. A friend opens it in Silvex and plays on from there. Your own saves are kept as a copy first, and Silvex keeps the newest five copies after your games by itself.

**Quicker controls with made frames on.** A real frame is shown the moment it is done, and the next pictures are predicted. In our test without a game that took 40 ms off the wait. On with 4x, with a switch to turn it off.

**Choose the upscaler.** MetalFX, FSR 3.1, FSR 1, Bicubic or Bilinear, and AMD's CAS as extra sharpening. Change them while you play. MetalFX stays the default: in our test it was closer to the true picture than FSR 3.1, and quicker.

**Apple's Metal HUD** as a choice for the figures in the game.

**Mods.** Drop a `.zip`, `.7z` or `.rar` on the new Mods page and switch it on. Works with `.dll` and `.asi` plugins, also ones made for ViceHook. Your game's files are never changed. A mod is a program that can read your files and use the internet, so add only ones you trust.

**Steady 40.** A new set for a MacBook Air M5 that aims at 40 frames a second on screen, whatever the game renders. It makes a third fewer pictures than 60 needs.

**Smoother 3x and 4x.** Each made frame shows the moment it is on your screen for, and text and the map stay whole.

**Steam Link.** Controllers of a phone, TV or handheld now reach the game. Nobody has played this way yet, so tell us how it goes.

**Esc shows the mouse.** It still opens the game's menu. A click goes back to the game. The arrow is never left frozen.

**Updates from the app.** Silvex asks GitHub only when you click.

**Its own engine, open source.** Silvex now uses its own engine, 1.3-19. The full source is attached below, under GPL-3.0. It builds on earlier open source work, credited in NOTICE.

The speed, the upscalers, the mods and Steam Link have not been measured in a game for this version. Your games, saves and settings stay.

## Install or update

1. Quit Silvex and your game. Open **Silvex.dmg** and drag **Silvex** onto **Applications**.
2. Apple has not notarized Silvex, so macOS blocks it the first time. If you downloaded it from this page and want to go on, open **System Settings → Privacy & Security** and choose **Open Anyway**.
3. In Silvex, open **Setup** and update the engine.

New here? You also need Apple's free Game Porting Toolkit and your own copy of a compatible game. The [setup guide](https://github.com/zidhuship/silvex#set-up) shows every step. The included engine needs macOS 26.4 or later and an Apple silicon Mac.

**Why is it not signed, and is it malware?** [A plain answer](https://github.com/zidhuship/silvex/blob/main/VISION.md#why-is-the-dmg-not-signed), with the reasons to worry too.

## Source code

You do not need it to play. `engine-1.3-19-source.tar.gz` is the source of the engine, with its Wine patches. The Wine and library sources the patches apply to are in the [1.2 release](https://github.com/zidhuship/silvex/releases/tag/v1.2). No game files are included.
