<p align="center"><img src="docs/icon.png" width="112" alt="Silvex icon"></p>

<h1 align="center">Silvex</h1>

<p align="center">A native game launcher for Apple Silicon Macs, by <a href="https://github.com/zidhuship">Sidharth S</a></p>

<p align="center">
<a href="https://github.com/zidhuship/silvex/releases/latest/download/Silvex.dmg"><img src="docs/download-silvex.svg" width="306" alt="Download Silvex 2.5.0"></a>
</p>

<p align="center">
<a href="https://buymeacoffee.com/zidhuxd"><img src="docs/buy-me-a-coffee.svg" width="143" alt="Buy me a coffee"></a>
<a href="https://t.me/+HoHORj9xV2QzY2E9"><img src="docs/get-help.svg" width="150" alt="Get help on Telegram"></a>
</p>

<p align="center"><img src="docs/play-page.png" width="480" alt="The Play page with a game selected and Automatic graphics"></p>

Silvex sets up the engine, tunes the picture for your Mac and starts the game you own. It runs on the **Silvex Engine**, which we develop and build ourselves. The launcher and the engine are both open source.

- **Smoother motion** with 2x, 3x and 4x frame generation
- **Sharp picture** with MetalFX or FSR, and finer detail on top
- **Steady play** that eases the load before a warm Mac slows down
- **Controller, keyboard and mouse**, mods, and saves you can share
- **Nine languages**, no account and no analytics

Silvex contains no game files or download links. Bring your own copy.

<a id="set-up"></a>

## Quick start

1. **Install.** [Download Silvex.dmg](https://github.com/zidhuship/silvex/releases/latest/download/Silvex.dmg) and drag **Silvex** onto **Applications**.
2. **Allow it once.** Apple has not checked the app, so macOS blocks it. If you want to go on, choose **System Settings → Privacy & Security → Open Anyway**. [Why it is not signed](VISION.md#why-is-the-dmg-not-signed)
3. **Install the engine.** Open **Setup** and follow the steps. You need Rosetta and Apple's free [Game Porting Toolkit](https://developer.apple.com/games/game-porting-toolkit/).
4. **Add your game** and click **Play**. The first minutes are slow while shaders compile.

## What you need

- An Apple Silicon Mac with 16 GB of memory. M3 or newer is better
- macOS 26.4 or newer. On macOS 15 to 26.3, Silvex builds an older engine on your Mac, which takes about an hour
- 2 GB for the engine and 4 GB for shaders, plus your game
- A compatible Xbox Series build that you are entitled to use

Tested on one Mac only, a MacBook Air M5 with 16 GB. The game itself draws far fewer than 60 frames a second there. The rest are made frames: they look smoother, but do not make the game faster.

## More

- [Guide](docs/guide.md): picture settings, controls, Steam Link, mods, saves, troubleshooting
- [Is it safe?](SECURITY.md) and [what is inside](docs/breakdown.md)
- [Vision](VISION.md) · [Measurements](docs/performance.md) · [Get help](https://t.me/+HoHORj9xV2QzY2E9)

<a id="build-silvex"></a>

## Build it yourself

You need Apple's Command Line Tools (`xcode-select --install`).

```bash
git clone https://github.com/zidhuship/silvex.git
```

```bash
./silvex/Silvex/build.sh --dmg
```

This builds the app without the ready-made engine. The DMG on the release page is built by [GitHub Actions](.github/workflows/release.yml), with an engine that was built beforehand.

## License

Made by [Sidharth S](https://github.com/zidhuship). [GPL-3.0-or-later](LICENSE), without warranty. With code by [Texasforever48](https://github.com/Texasforever48). The source of the Silvex Engine is in the [engine branch](https://github.com/zidhuship/silvex/tree/engine), and [NOTICE](NOTICE) has its history and credits. Not affiliated with any game developer, publisher or platform holder.
