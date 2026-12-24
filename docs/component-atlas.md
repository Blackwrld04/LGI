# Component behavior atlas

This is a coverage inventory, not a list of proven macOS behaviors. Full experiments below remain pending. The [design evidence](design-evidence.md) adds partial observations of material endpoints, scrolled preview content, native controls and transparency states. The reference configuration is [observed separately](../evidence/macos/2026-12-24/observations.md). “LGI boundary” describes a proposed implementation responsibility, not a recovered Apple architecture. Source identifiers resolve in the [source register](sources.md).

## Material anatomy

Apple describes an adaptive navigation/control material with lensing, translucency and interaction responses [A1–A3]. These public descriptions do not expose its shader graph. LGI must distinguish the following independently testable properties:

| Property | What an experiment must distinguish | Proposed LGI responsibility |
| --- | --- | --- |
| Translucency | Background contribution versus a uniformly tinted foreground | Premultiplied compositing and explicit material opacity |
| Blur | Background high-frequency detail attenuation versus simple dimming | Compositor background pass, bounded by shape and effect extent |
| Refraction | Displacement of a known grid near/inside the boundary | Compositor-owned backdrop sampling and displacement field |
| Boundary highlight | Edge response versus a static painted outline | Shape geometry and independently parameterized highlight |
| Shadow | Separation outside the shape versus foreground darkening | Correct stacking and damage expansion |
| Tint/adaptivity | Material changes as background luminance/color changes | Material policy separated from content rendering |
| Text/icon legibility | Foreground contrast over alternating backgrounds | Foreground palette and fallback policy |
| Shape morph | Continuous contour versus crossfade between two shapes | Shared transition state, interruptible interpolation |
| Interaction response | Local pointer/press response versus time-only animation | Input-local state linked to material state |
| Accessibility fallback | Reduced transparency/motion behavior | Explicit alternative material and motion policies |

The separation above is an experiment design. It does not assert that Apple implements ten separate passes.

## Dock: proposed behavioral contract

Apple's Dock guides document launch/access and configurable presentation [A4–A5]. This machine's selected settings are observations, not proof that all documented options were exercised.

| ID | Component/state | Function and behavior to capture | LGI boundary | Evidence required |
| --- | --- | --- | --- | --- |
| D01 | Shelf, resting | Material over wallpaper, text and moving content; border and shadow extent | Shell geometry plus compositor material | Still pairs over known backgrounds; inspect actual backdrop contribution |
| D02 | Hover/magnification | Icon center displacement, size, neighbors and label; repeat with magnification enabled/disabled | Dock layout and input mapping | Pointer path plus frame sequence; normalized size/distance curves |
| D03 | Launch | Click cold app, observe feedback, then first mapped window | Launcher plus app lifecycle model | Input timestamp, launch acknowledgment and window event; failure case |
| D04 | Running/active | Distinguish pinned, running, focused, minimized, closed and failed | App identity and compositor state adapter | Event sequence with one and several windows; no inference from icon alone |
| D05 | Window selection | Click app with multiple windows or windows on another workspace | Window-control adapter | Resulting focus/workspace state and menu choices |
| D06 | Minimize/restore | Target geometry, Scale/Genie distinction, interruption and restore origin | Compositor transition; dock target geometry | Paired trajectories; first/last frames and event correlation |
| D07 | Auto-hide | Edge reveal, delay, leave behavior, modal interaction and fullscreen | Shell state plus compositor edge policy | Entry/exit traces across all positions; threshold measured, not guessed |
| D08 | Reorder/pinning | Drag placeholder, reorder, remove and persistence after restart | Persistent app model and drag controller | Before/after order and restart check |
| D09 | Context menu | Secondary click, keyboard selection, dismiss, action dispatch | Popup/focus handling plus app actions | Full menu states and event results on harmless sample app |
| D10 | Badges/attention | Count, dot and attention animation as separate semantic states | App integration adapter | Controlled state changes and clear/reset behavior; no synthetic badge claims |
| D11 | Folders/stacks | Open/close, list/grid presentation, overflow and file activation | File browser integration | Test fixtures; no personal folders in published captures |
| D12 | Tooltip | Delay, placement, collision and dismiss on movement | Dock popup layout | Short/long labels, boundary icons, keyboard parity |
| D13 | Drop targets | Accepted/rejected payloads and visible target feedback | Drag-and-drop adapter | Harmless fixture files and resulting application action |
| D14 | Overflow/scale | Many items, changed dock size and fractional display scale | Layout, icon resolution and hit regions | Geometry at small/large counts and scales; no clipped target |
| D15 | Multiple displays | Output selection, lower edge at monitor seams and workspace ownership | Per-output shell/controller | Two displays, mixed scales, disconnect/reconnect |

Linux integration evidence: layer-shell controls placement and input semantics [L4]. App discovery/launch and icon lookup use desktop entries and icon themes [S1–S2]. Window enumeration [L5] is distinct from control [L6]. App activation is compositor-mediated [L7]. Neither a process name nor a visible icon is a reliable window identity. Exact adapter support is pending on every Linux target.

Proposed dock state model: `hidden → revealing → visible → hiding`, with separate focus, drag and menu states. Pointer reversal cancels the previous transition. Pinning is persistent app data; running/focused/minimized are runtime state. The render loop should settle when no state or backdrop changes. These are LGI requirements, not measured macOS state machines.

## Desktop and application surfaces

| ID | Component | Function and behavior to capture | Proposed LGI boundary | Evidence required |
| --- | --- | --- | --- | --- |
| C01 | Menu bar | Global status, active app menus, menus opening/dismissing and fullscreen visibility | Shell plus app-menu adapter | Active app change, narrow output and keyboard traversal |
| C02 | Control center | Panel expansion, nested controls, sliders, toggles and return focus | Shell popup with typed service adapters | Open/close and harmless volume/brightness fixture interactions |
| C03 | Notification banners | Arrival, replacement, actions, timeout, hover pause and history | Notification service plus shell presentation [S3] | Test notifications with fixed IDs; replacement/close/action logs |
| C04 | Tooltips/popovers | Anchor tracking, placement, outside dismissal and focus restoration | Toolkit popup roles | Resize/move parent; keyboard escape; screen edge |
| C05 | Context menus | Pointer/keyboard open, submenu collision and selected action | Toolkit and compositor popup handling | Nested test menu near every output edge |
| C06 | Title bars/window controls | Close/minimize/maximize/fullscreen distinctions and hit targets | Toolkit decoration or compositor decoration | Test application with predictable window state |
| C07 | Window movement/resize | Content clipping, live backdrop updates and pointer tracking | Compositor and client configure handling | Checkerboard behind window; rapid reversal; resizing lag |
| C08 | Tiling/snapping | Edge thresholds, preview, commit/cancel and restore geometry | Window manager | Edge/corner/Option combinations on reference; local settings recorded |
| C09 | Fullscreen | Entry/exit, dock/menu visibility and display ownership | Compositor/workspace manager | Interrupted transition and second display |
| C10 | Mission Control/overview | Window thumbnail layout, selection and workspace transitions | Compositor scene graph | Window churn during overview; selection returns correct focus |
| C11 | App switcher | App versus window grouping; minimized-window behavior | Shell plus window adapter | Multiple windows and minimized app; keyboard reversal |
| C12 | Search/app launcher | Query, results, keyboard choice, cold launch and no-result state | Search model plus launch adapter | Fixed local fixture entries; startup-to-first-result timing |
| C13 | Sidebars/toolbars | Content separation, scroll-edge response and selection | Application toolkit/material integration | Scroll text behind toolbar; independent foreground text layer |
| C14 | Buttons/toggles/sliders | Rest/hover/press/disabled/focus and drag interruption | Toolkit input and material state | Semantic state plus filmstrip; reduced motion repeat |
| C15 | Sheets/dialogs | Parent attachment, modal focus, background interaction and dismiss | Toolkit/application workflow | Harmless demo dialog with cancel and focus restoration |
| C16 | Desktop widgets | Resting material, wallpaper response and desktop reveal | Widget host | Desktop-reveal sequence with fixture data |
| C17 | Wallpaper/background | Static versus moving backdrop and material dependency | Background source and compositor | Static image, scrolling grid and bounded animation |
| C18 | Cursor/drag icon | Hotspot, shape, scaling and independent pointer motion | Input/cursor path | Mixed-scale outputs and screen capture cursor inclusion |
| C19 | OSDs | Volume/brightness indicators, coalesced updates and dismissal | Shell plus service state | Repeated small changes; actual value and OSD stay aligned |
| C20 | Display/settings changes | Live theme, scale, motion and transparency changes | Shared settings contract | No stale material after settings update; app and shell agreement |

No cross-desktop global app-menu parity, badge protocol, window preview API or magnification curve has been established. Each requires a specific backend and evidence. The notification specification does not standardize every Dock annotation [S3].

## Coverage boundary

The atlas currently inventories 35 shell/component experiments and ten material properties. It does not claim to enumerate every OS component. Audio rendering, boot experience, authentication, networking internals and device drivers beyond the display/input path are outside this collection. Twelve native-window captures now support the limited design observations linked above. They do not complete the full interaction experiments, live Dock captures or Linux verification.
