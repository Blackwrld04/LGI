# Source register

Checked 24 December 2026. Links target upstream documentation or a readable rendering of upstream protocol XML. Protocol existence is not an interoperability result. Pages labelled latest can change; a future implementation report must pin its exact source revision and installed protocol versions.

## Apple design and behavior

| ID | Source | What it supports | What it does not prove |
| --- | --- | --- | --- |
| A1 | [Meet Liquid Glass, WWDC25](https://developer.apple.com/videos/play/wwdc2025/219/) | Public material intent: lensing, adaptivity, interaction, navigation-layer use | Private shader code, pass counts, resource use or identical behavior on every OS build |
| A2 | [Materials, Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/materials) | Material roles and hierarchy | Dock implementation internals |
| A3 | [Applying Liquid Glass to custom views](https://developer.apple.com/documentation/SwiftUI/Applying-Liquid-Glass-to-custom-views) | Supported SwiftUI material integration and effect grouping | A Linux rendering API or recovered Apple implementation |
| A4 | [Change Desktop & Dock settings](https://support.apple.com/en-nz/guide/mac-help/mchlp1119/mac) | Documented desktop/window/Dock options | This machine's selected settings or measured timing |
| A5 | [Use the Dock on Mac](https://support.apple.com/en-ae/guide/mac-help/-mh35859/mac) | Dock access, badges and customization | Detailed animation curves or per-frame material response |
| A6 | [Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md) | macOS system typography and documented size guidance | Exact fonts/weights of individual captured controls |
| A7 | [Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md) | Motion design guidance | Locally measured timing or spring coefficients |
| A8 | [Icons](https://developer.apple.com/design/human-interface-guidelines/icons.md) | Platform icon design guidance | Extracted assets or exact observed symbol identifiers |
| A9 | [Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md) | Platform layout guidance | Exact app/window dimensions in this run |

Apple documentation pages may serve a JavaScript shell to some clients. Public search excerpts and the WWDC description were readable during collection; no full documentation archive or transcript was retained. The locally observed macOS 27.2.1 settings take precedence when describing this machine's configuration. WWDC25 is a historical design reference, not proof of every later revision.

The typography, motion, icons and layout pages were read through their linked Markdown representations when the HTML pages returned JavaScript shells. [Twelve native captures](design-evidence.md) now provide direct visual evidence within the documented capture limits.

## Linux graphics and shell protocols

| ID | Source | Claim boundary |
| --- | --- | --- |
| L1 | [Wayland architecture and GPU buffer exchange](https://wayland.freedesktop.org/docs/book/Architecture.html) | Client/compositor rendering responsibilities and buffer exchange |
| L2 | [Wayland protocol specification](https://wayland.freedesktop.org/docs/html/apa.html) | Surface state, damage, frame callbacks and buffer lifetime |
| L3 | [Kernel mode setting](https://www.kernel.org/doc/html/latest/gpu/drm-kms.html) | Display object model and atomic state validation/commit |
| L4 | [wlr layer shell](https://wayland.app/protocols/wlr-layer-shell-unstable-v1) | Layer roles, anchors, exclusive regions and keyboard interactivity; not universal compositor support |
| L5 | [ext foreign toplevel list](https://wayland.app/protocols/ext-foreign-toplevel-list-v1) | Minimal window handles and identity metadata; not a complete window-control API |
| L6 | [wlr foreign toplevel management](https://wayland.app/protocols/wlr-foreign-toplevel-management-unstable-v1) | Window state and management requests where exposed |
| L7 | [XDG activation](https://wayland.app/protocols/xdg-activation-v1) | Activation token interface; compositor retains policy |
| L8 | [Background effect v1](https://wayland.app/protocols/ext-background-effect-v1) | Current blur-region request and dynamic capabilities; not arbitrary custom refraction |
| L9 | [DRM synchronization object](https://wayland.app/protocols/linux-drm-syncobj-v1) | Buffer synchronization using timeline points |
| L10 | [Presentation time](https://wayland.app/protocols/presentation-time) | Realized presentation feedback and clock identity |
| L11 | [Fractional scale v1](https://wayland.app/protocols/fractional-scale-v1) | Preferred fractional scale negotiation |
| L12 | [Color management v1](https://wayland.app/protocols/color-management-v1) | Color descriptions and output/surface color information |

Wayland Explorer links each protocol page to its upstream XML. For implementation, record the XML revision and negotiated interface version. Unstable/staging status and feature advertisements must not be translated into “works on every Linux desktop.” No compositor compatibility matrix has been executed for this library.

## Desktop integration and instruments

| ID | Source | Claim boundary |
| --- | --- | --- |
| S1 | [Desktop Entry Specification](https://specifications.freedesktop.org/desktop-entry/latest/) | Application metadata, launch fields and actions |
| S2 | [Icon Theme Specification](https://specifications.freedesktop.org/icon-theme/latest/) | Icon lookup, sizes and theme inheritance |
| S3 | [Desktop Notifications Specification](https://specifications.freedesktop.org/notification/latest/) | Notification service; does not standardize all dock badges or app-menu behavior |
| S4 | [XDG Desktop Portal ScreenCast](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.ScreenCast.html) | Portal-mediated capture interface; backend/tool support and capture overhead still need testing |
| M1 | [DRM client usage stats](https://docs.kernel.org/gpu/drm-usage-stats.html) | Driver-dependent GPU client accounting and shared-client identity |
| M2 | [Mesa environment variables](https://docs.mesa3d.org/envvars.html) | Gallium HUD capabilities on applicable Mesa paths, not universal GPU telemetry |

## Local evidence sources

- `sw_vers`: reported OS product/version/build.
- `system_profiler SPHardwareDataType SPDisplaysDataType -json`: selected hardware/display fields only.
- Native System Settings accessibility state: the specific Dock, Appearance, Display and Motion values transcribed in [observations](../evidence/macos/2026-12-24/observations.md).
- `ps -axo pcpu=,rss=,comm=`: filtered to Dock, WindowServer, ControlCenter and SystemUIServer by the [collector](../tools/capture_macos_baseline.py).

The collector retains no command arguments or general app inventory. No external benchmark result is presented as an LGI measurement.
