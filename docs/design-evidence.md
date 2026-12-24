# Native design evidence

Collected 24 December 2026 on the [reference Mac](../evidence/macos/2026-12-24/observations.md). This collection adds twelve actual native-window captures, recorded scenario context and reproducible raster measurements. It is a reference study, not a Linux interface or a claim of complete desktop coverage.

## Material comparisons

These are the built-in Liquid Glass preview in System Settings. They demonstrate that preview's appearance under the selected settings; they do not establish that the Dock uses the same geometry or rendering path.

| Appearance | Tint 0 | Tint 1 |
| --- | --- | --- |
| Dark | [Clear endpoint](../evidence/design/2026-12-24/appearance-dark-clear.jpg) | [Tinted endpoint](../evidence/design/2026-12-24/appearance-dark-tinted.jpg) |
| Light | [Clear endpoint](../evidence/design/2026-12-24/appearance-light-clear.jpg) | [Tinted endpoint](../evidence/design/2026-12-24/appearance-light-tinted.jpg) |

![Native dark material preview and controls](../evidence/design/2026-12-24/appearance-dark-clear.jpg)

Observed: the clear endpoint leaves architectural edges visible through the search capsule, with local warping visible in the preview. At the tinted endpoint, that capsule is more uniform and background detail is suppressed. The light reference uses dark foreground symbols; the dark reference uses light foreground symbols. These are visual observations. Opacity, blur radius, refractive index and shader pass count were not recovered.

Additional captures:

- [Midpoint tint](../evidence/design/2026-12-24/appearance-dark-midpoint.jpg): native slider value 0.5. This is a parameter sample, not the midpoint of a timed animation.
- [Scrolled preview](../evidence/design/2026-12-24/appearance-dark-scrolled.jpg): the preview's toolbar stays in the same location while different content lies beneath it. Background detail remains visible through the material over text. The corresponding scrollbar accessibility value changed from 0 to approximately 0.167. This is before/after evidence, not a recording of the scroll trajectory.

The preview photograph and symbols are part of Apple's captured interface, not separately extracted artwork or reusable LGI assets.

## Geometry measured from the captures

All bounds below are image pixels, with origin at the upper left. Manual edges have approximately ±2 px uncertainty. They describe visible shapes, not accessibility hit regions or exact source layout constants. Full bounds and methods are in [measurements.json](../evidence/design/2026-12-24/measurements.json).

| Element | Observed raster dimensions | Source |
| --- | --- | --- |
| Settings window | 1472 × 2112 px | All settings captures |
| Sidebar divider | Around x = 455 px | Dark clear |
| Back/forward capsule | About 146 × 72 px | Dark clear |
| Sidebar search field | About 416 × 56 px | Dark clear |
| Appearance group | About 936 × 638 px | Dark clear |
| Material preview viewport | About 536 × 360 px | Dark clear |
| Share/more capsule | About 147 × 72 px | Dark clear |
| Copy circle | About 74 × 72 px | Dark clear |
| Search capsule | About 255 × 72 px | Dark clear |
| Preview control gaps | About 14 px horizontally | Dark clear |
| Reduce transparency switch | About 72 × 32 px | Accessibility off |
| Calculator window | 460 × 816 px | Calculator rest |
| Calculator key circle | About 96 × 96 px | Calculator rest |
| Calculator key pitch/gap | About 108 px / 12 px | Calculator rest |

The settings accessibility splitter reported 227.5 while its raster divider lies near x = 455, consistent with approximately two captured pixels per logical unit for that window. This is a local calibration, not proof of the physical screen DPI or a universal scale for every app. Embedded JPEG DPI metadata is 72 and must not be interpreted as display density.

The visible material ends are broadly semicircular. Their approximate 72 px height suggests a roughly 36 px cap radius in these samples. That is an appearance estimate, not proof of a perfect capsule equation, a universal corner radius or the Dock's shape. Window corners use a different contour; do not apply one radius to every component.

## Color and surface samples

Median patches were read from the original JPEGs and separately transformed using their embedded Display ICC profile to sRGB for comparison. The following values are the transformed patch medians; the raw values, coordinates and profile description are retained in the measurement file.

| Sampled region | Dark reference RGB | Light reference RGB |
| --- | --- | --- |
| Content background | 32, 31, 36 | 255, 255, 255 |
| Group surface | 39, 38, 43 | 247, 247, 247 |
| Sidebar background | 37, 37, 49 | 237, 237, 239 |
| Unfilled slider track | 60, 59, 64 | 223, 223, 223 |

These are sampled rendered colors, not recovered semantic tokens. JPEG compression, color management, background tint and window state affect them. The translucent preview changes with underlying content; assigning it one fixed RGB value would discard part of the observed behavior. Selection and focus use visible blue accents, while inactive and disabled controls remain visually distinct.

## Typography and iconography

Observed hierarchy in the settings captures: window title; section heading; row label; secondary description/value; compact control label. Secondary text is lower contrast, and labels wrap when space is constrained. Outline symbols are centered within material controls; text and symbols remain separate from the background effect. The screenshots retain examples of search, share, overflow, copy, navigation arrows, switches, radio buttons and icon-style choices.

[Apple's typography guidance](https://developer.apple.com/design/human-interface-guidelines/typography.md) identifies SF Pro as the macOS system font and lists 13 pt as the default and 10 pt as the minimum recommended macOS text size. It also describes optical sizing and system-control font variants. Those are documented platform references, not a measurement that every captured label is 13 pt. Exact font names, weights, tracking and point sizes of these individual controls were not extracted.

Two reproducible raster ink measurements from [Calculator at rest](../evidence/design/2026-12-24/calculator-dark-rest.jpg): the key “7” occupies 21 × 31 px above the specified brightness threshold; the result “0” occupies 32 × 45 px. These measure visible glyph ink, not font em size. Do not convert them directly into a Linux font size.

For Linux, use platform-appropriate fonts and independently licensed icons. The captured proprietary fonts and symbols are not bundled as reusable assets. See Apple's [icon guidance](https://developer.apple.com/design/human-interface-guidelines/icons.md) for documented design intent; exact symbol identifiers and stroke constants remain unmeasured here.

## Interaction and accessibility states

| Captured evidence | What it establishes | Limit |
| --- | --- | --- |
| [Transparency off](../evidence/design/2026-12-24/accessibility-transparency-off.jpg) / [on](../evidence/design/2026-12-24/accessibility-transparency-on.jpg) | Selected switch states and native settings surfaces under each preference | Does not measure all applications' fallback materials |
| [Calculator rest](../evidence/design/2026-12-24/calculator-dark-rest.jpg) / [operator entered](../evidence/design/2026-12-24/calculator-dark-operator.jpg) | Input/result change and control-label change after entering `1 +` | No pressed-frame trajectory or operator highlight curve established |
| [Calculator under light system appearance](../evidence/design/2026-12-24/calculator-light-system-dark-surface.jpg) | Captured Calculator surface stayed dark while system appearance was light | Per-app cause was not established; this is not a light Calculator reference |
| [Dock settings](../evidence/design/2026-12-24/dock-settings-dark.jpg) | Sliders, popups, switches and selected Dock policy | Not the Dock shelf or its animation |
| Focused search field in theme captures | Visible focus ring and insertion state | No complete keyboard traversal or hit-area validation |

Visible pointer/halo pixels may be added by capture tooling. They are excluded from material, shadow and cursor-design conclusions. A captured background window is not assumed to be the active/key window; gray Calculator traffic controls are retained as seen.

No timing values are inferred from screenshot request start/end timestamps. They describe collection calls, not presented frame times. Apple's [motion guidance](https://developer.apple.com/design/human-interface-guidelines/motion.md) is a source for design intent, not evidence of local spring coefficients or durations. The [layout guidance](https://developer.apple.com/design/human-interface-guidelines/layout.md) is likewise distinct from the raster dimensions above.

## Provenance and reproduction

[capture-log.json](../evidence/design/2026-12-24/capture-log.json) records scenario notes, call timestamps, file names and SHA-256 checksums. Paired `.ax.txt` files preserve the accessibility response returned at collection time. Those responses may be excerpts, diffs or unchanged-state messages; they are not guaranteed complete trees. The control values were separately observed during the interactions and are identified in the scenario notes.

The capture API returned JPEG bytes. Files were given the matching `.jpg` extension without decoding/re-encoding; no screenshot was cropped, repainted, scaled or otherwise edited. Images preserve their ICC profile. Metadata and retained text were checked for unrelated account content. Settings used a search-results sidebar to avoid publishing the account sidebar.

Reproduce the numerical analysis with Python 3 and the Pillow version recorded in `measurements.json`:

```sh
uv run --with pillow python tools/measure_design_captures.py evidence/design/2026-12-24
```

The analysis writes JSON only and does not change any capture. It rechecks dimensions, hashes, color patches and glyph thresholds; the geometry estimates are explicitly marked manual.

Original dark appearance, tint 0 and Reduce Transparency off were restored. Reduce Motion was not changed. The prior Calculator expression/result was restored after the test. The settings search page remains open.

## Uncaptured design evidence

Direct access to Dock and Control Center timed out in the available native capture interface. Finder's desktop capture omitted their composited layers. A menu's accessibility content was readable, but its screenshot was unavailable. The interface exposed no video recording stream. Consequently, live Dock geometry, magnification, minimize/restore motion, menu shadows, Control Center, timed morphing, reduced-motion comparison and mixed-display behavior are still unverified.

These are capture limits, not findings that the OS lacks those behaviors. No mockup or generated frame is substituted for them. A full-desktop recording route is required to close those gaps.
