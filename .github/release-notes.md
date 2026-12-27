# Silvex 2.4.1

**One file behind the antivirus warnings is out.** Four of 60 scanners warned about the 2.4.0 disk image. We scanned the engine piece by piece and found a file that sets them off: `fsutil.exe`, a tiny tool that comes with Wine and makes a second name for a file. We read its code and found nothing harmful in it. Nothing in Silvex uses it, so engine 1.3-20 leaves it out. Everything else in the engine is the same.

Warnings remain: [2 of 43 scanners](https://www.virustotal.com/gui/file/a0d502cdafdd5f75fec9a1380807a7e680e0f7b169a3948b9e6a770deaf9100d), Avira and WithSecure, still warn about this version, so at least one more file sets them off. Twenty others gave no answer. [What we found and what we could not check](https://github.com/zidhuship/silvex/blob/main/SAFETY.md).

We tested this engine without a game. Your games, saves and settings stay. Everything new in 2.4 is on the [2.4.0 page](https://github.com/zidhuship/silvex/releases/tag/v2.4.0).

## Install or update

1. Quit Silvex and your game. Open **Silvex.dmg** and drag **Silvex** onto **Applications**.
2. Apple has not notarized Silvex, so macOS blocks it the first time. If you downloaded it from this page and want to go on, open **System Settings → Privacy & Security** and choose **Open Anyway**.
3. In Silvex, open **Setup** and update the engine.

New here? You also need Apple's free Game Porting Toolkit and your own copy of a compatible game. The [setup guide](https://github.com/zidhuship/silvex#set-up) shows every step. The included engine needs macOS 26.4 or later and an Apple silicon Mac.

**Why is it not signed, and is it malware?** [A plain answer](https://github.com/zidhuship/silvex/blob/main/VISION.md#why-is-the-dmg-not-signed), with the reasons to worry too.

## Source code

You do not need it to play. `engine-1.3-20-source.tar.gz` is the source of the engine, with its Wine patches. The Wine and library sources the patches apply to are in the [1.2 release](https://github.com/zidhuship/silvex/releases/tag/v1.2). No game files are included.
