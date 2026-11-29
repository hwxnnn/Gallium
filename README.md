<div align="center">
    <img src="core/resources/branding/app_icon/raw.png"
        title="Gallium" alt="Gallium logo" width="120" />
    <h1>Gallium</h1>
    <p>
        Safari's native macOS interface, powered by Helium's Chromium privacy engine.
    </p>
</div>

Gallium is a macOS-focused browser fork of [Helium](https://github.com/imputnet/helium)
that pairs Helium's privacy-hardened Chromium engine with a native AppKit interface
designed to match Safari on macOS 26+.

## Repository layout

- `patches/` — Unified quilt patch stack (core Chromium/Helium privacy patches, macOS
  platform patches, and Gallium's native AppKit Safari UI) ordered by `patches/series`.
- `core/` — Chromium version pins, `flags.gn`, pruning/substitution lists, i18n data,
  branding resources, and Python build utilities.
- `resources/` — macOS app icons (`Assets.car`, `app.icns`) and DMG packaging assets.
- `dev.sh`, `build.sh`, `env.sh`, `devutils/` — Development, quilt, build, and macOS
  packaging scripts.
- `build/` *(gitignored)* — Local Chromium checkout (`build/src`) and build output
  (`build/src/out/Default/Gallium.app`).

## Quick start

See [docs/building.md](docs/building.md) for full prerequisites and release packaging instructions.

```zsh
source ./dev.sh
he setup    # first time only: fetches Chromium, applies patches, generates GN build files
he build    # builds build/src/out/Default/Gallium.app
he run      # launches Gallium with a dedicated dev profile
```

## Credits

- [The Chromium Project](https://www.chromium.org/)
- [ungoogled-chromium](https://github.com/ungoogled-software/ungoogled-chromium)
- [Helium](https://github.com/imputnet/helium)
- Additional upstream patches from Inox, Debian, Bromite, Iridium Browser, and Brave.

## License

All code, patches, modified portions of imported code or patches, and other content
unique to Gallium are licensed under GPL-3.0. See [LICENSE](LICENSE).

Content imported from other projects retains its original license (for example, unmodified
code imported from ungoogled-chromium remains under the BSD 3-Clause license in
[LICENSE.ungoogled_chromium](LICENSE.ungoogled_chromium)).
