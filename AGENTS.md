# Gallium

Gallium is a browser with Safari's UI and Helium's guts: Helium's Chromium
engine, privacy patches and features, behind a native AppKit interface that
looks and moves exactly like Safari on macOS 26.

## The standard

- **Port Safari's UI and animations 1:1, pixel for pixel.** Sizes, positions,
  colors, materials, fonts, icons, timing and easing all match the Safari on
  this Mac. "Close" is not done; a few points or gray levels off is a bug.
- **Measure, never guess.** Every number in the UI should trace back to a
  measurement of Safari, and the code comment says so ("Safari's sidebar is
  240pt wide", "measured from Safari's frames: 0.36s").
- **Match every state.** Check the active and the inactive window, light and
  dark appearance, one tab and many, hover and pressed, Reduce Motion and
  Reduce Transparency, full screen and windowed. Fixing one state must not
  break another.
- **Where Safari has nothing equivalent** (a Chromium-only feature, a setting
  Safari lacks), design it the way someone on Safari's team at Apple would:
  native AppKit controls, SF Symbols, Liquid Glass where Apple uses it, the
  Human Interface Guidelines, and the spacing, type and motion of Safari's
  neighboring UI. It should look like it shipped with macOS.
- **Behavior matches too**, not just looks: what a click, a shortcut, a hover
  or a drag does, and what happens in edge cases (the last tab, a new window,
  a closed sidebar).

## Measuring Safari

- **Geometry:** read Safari's accessibility tree (element frames in points).
  It gives exact frames for rows, buttons, text and images.
- **Colors:** sample pixels from window captures of Safari and Gallium side by
  side. Compare over the same backdrop and in the same window state, or the
  numbers mean nothing. Compare ratios to a neighbor (titlebar, track) when
  backdrops differ.
- **Animations:** record Safari's window frame by frame (a small
  ScreenCaptureKit tool that captures only that window works well), track a
  feature such as a divider's x per frame, and fit a curve: duration plus a
  cubic bezier or a spring. Record Gallium the same way and compare the 50%,
  90% and 98% times. The first captured frame after the window has been idle
  can arrive late; don't mistake that for a stall.
- **Stock AppKit behavior** (split views, toolbars, glass): build a tiny
  AppKit test app and measure it, rather than assuming what AppKit does.
- **Safari can only be looked at, not driven, by agents.** Ask the user to
  perform an action in Safari (toggle the sidebar, open a tab) while you
  capture. Never script around that.
- Keep captures to the windows being compared; don't record whole screens.

## Where things live

- This repository is a self-contained macOS monorepo. The Chromium checkout
  lives in `build/src` (gitignored).
- Core Chromium configuration, pruning/substitution lists, i18n data, branding
  resources, and build utilities live in `core/`.
- Gallium's AppKit UI: `build/src/chrome/browser/ui/cocoa/gallium/` (toolbar,
  tab bar, unified address field, sidebar, Tab Overview, hover previews,
  popovers).
- The bridge between Chromium and that UI:
  `build/src/chrome/browser/ui/views/gallium/` (`appkit_toolbar_mac.mm` owns
  the toolbar, sidebar and overview for a window;
  `native_frame_materials_mac.mm` draws the window's materials).
- Patches: all core, macOS platform, and Gallium UI patches live in a single
  unified `patches/` directory ordered by `patches/series`.

## Build, run, patch

- Build: `zsh -c 'source ./dev.sh && he build'` (incremental builds take
  seconds to minutes).
- Run: quit Gallium (`osascript -e 'quit app id "net.imput.gallium"'`), then
  `open build/src/out/Default/Gallium.app` (or `he run` for a dev profile).
- Patches are managed with quilt. From the repo root, run
  `source devutils/set_quilt_vars.sh`, then work in `build/src`.
- **`quilt add` a file before editing it** if the top patch doesn't already
  track it (`quilt files` lists them). Adding it after the edit records your
  changes as the original and loses them from the patch.
- After changes: build, check the change in the running app, then
  `quilt refresh` (updates `patches/` directly).
- Comment in the existing style: say what Safari does and why the code
  matches it, with the measured numbers. No commented-out code, no temporary
  logging left behind.

## Hard-won AppKit and Chromium lessons

- `NSImageView` replaces its layer's `contents` when it redraws. Show images
  set through `layer.contents` in a plain layer-backed `NSView`.
- Every Gallium window's `NSToolbar` shares one identifier, so AppKit copies
  item insertions and removals to all windows. Keep items in every toolbar and
  toggle `hidden` per window instead of adding or removing them.
- `NSToolbar` animates its items' moves itself. Changing an item's width every
  frame restarts that animation and stutters, and implicit animations don't
  move toolbar layout. Prefer moving toolbar items once, at the start.
- A source-list `NSOutlineView`'s scroll view inserts its own
  `NSVisualEffectView` behind the rows, which hides anything you put behind
  the list.
- `NSGlassEffectView` renders duller and darker in inactive windows and
  ignores a backing color there. Measure glass in both window states.
- Gallium's AppKit location bar is destroyed with the window, before
  `BrowserWindowFeatures` tears down. Anything that observes its omnibox must
  stop observing first, or closing a window crashes.
- Timer-driven animations in the browser process: use `gfx::CubicBezier` and
  `base::TimeTicks`, and drive views and the page together so they never drift
  apart.

## Ground rules

- Don't commit, push or open pull requests unless the user asks.
- Never push to or open pull requests against `imputnet` repositories.
  Gallium is its own fork.
- Report what was verified and what wasn't. If something couldn't be checked
  in the running app, say so.
